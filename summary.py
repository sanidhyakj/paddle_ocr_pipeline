import os
import json
import shutil
from pathlib import Path
from openai import OpenAI
from transformers import AutoTokenizer
import requests

# === Load configuration ===
with open("config.json", "r") as f:
    config = json.load(f)

intermediate_root = config["intermediate_dir"]
output_root = config["final_output_dir"]
os.makedirs(output_root, exist_ok=True)

# === Model & Tokenization Config ===
MODEL_CHOICE = config["model_choice"]

# === Model 1: Ollama Config ===
OLLAMA_BASE_URL = "http://10.0.100.2:11434"
OLLAMA_MODEL = "llama4:maverick"

# === Model 2: HF OpenAI-Compatible API Config ===
API_KEY = "hf-1234567"
HF_BASE_URL = "http://77.37.126.131:8080/v1"
HF_MODEL_NAME = "NousResearch/Hermes-3-Llama-3.1-8B"
MAX_INPUT_TOKENS = 4000
MAX_OUTPUT_TOKENS = 1024
DEFAULT_WORD_LIMIT = 300

# === OpenAI-compatible Client for Model 2 ===
client = OpenAI(api_key=API_KEY, base_url=HF_BASE_URL)

# === Load tokenizer (for both models, same tokenizer assumed) ===
tokenizer = AutoTokenizer.from_pretrained(HF_MODEL_NAME)

# === Prompt Template ===
map_prompt_template = f"Write a summary of the following text in about {DEFAULT_WORD_LIMIT} words:\n{{text}}"

# === Summarization Function ===
def summarize_with_model(prompt_text):
    try:
        if MODEL_CHOICE == 1:
            # --- Model 1: Ollama ---
            payload = {
                "model": OLLAMA_MODEL,
                "stream": False,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant that summarizes text."},
                    {"role": "user", "content": prompt_text}
                ]
            }
            response = requests.post(
                f"{OLLAMA_BASE_URL}/api/chat",
                headers={"Content-Type": "application/json"},
                json=payload
            )
            if response.status_code == 200:
                return response.json()['message']['content'].strip()
            else:
                print(f"❌ Ollama API error {response.status_code}: {response.text}")
                return None

        elif MODEL_CHOICE == 2:
            # --- Model 2: HF OpenAI-compatible ---
            response = client.chat.completions.create(
                model=HF_MODEL_NAME,
                max_tokens=MAX_OUTPUT_TOKENS,
                temperature=0.3,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that summarizes text."},
                    {"role": "user", "content": prompt_text}
                ]
            )
            return response.choices[0].message.content.strip()

        else:
            raise ValueError("Invalid model_choice in config.json (must be 1 or 2)")

    except Exception as e:
        print(f"❌ Summarization error: {e}")
        return None


# === Chunk paragraphs safely ===
def chunk_paragraphs(paragraphs, max_tokens=MAX_INPUT_TOKENS):
    chunks = []
    current_chunk = []
    token_count = 0

    for para in paragraphs:
        tokens = tokenizer.encode(para, add_special_tokens=False)
        if token_count + len(tokens) > max_tokens:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = [para]
            token_count = len(tokens)
        else:
            current_chunk.append(para)
            token_count += len(tokens)

    if current_chunk:
        chunks.append(current_chunk)

    return chunks

# === Process folders ===
for folder_name in sorted(os.listdir(intermediate_root)):
    folder_path = os.path.join(intermediate_root, folder_name)
    if not os.path.isdir(folder_path):
        continue

    print(f"\n📁 Summarizing folder: {folder_name}")
    all_texts = []

    # Collect paragraphs
    for file in sorted(os.listdir(folder_path)):
        if file.endswith("_paragraphs.json"):
            file_path = os.path.join(folder_path, file)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for para in data.get("paragraphs", []):
                        translation = para.get("translation", "").strip()
                        if translation:
                            all_texts.append(translation)
            except Exception as e:
                print(f"⚠️ Failed to read {file_path}: {e}")

    if not all_texts:
        print(f"❌ No translated text in {folder_name}. Skipping.")
        continue

    # Chunk safely by token length
    text_chunks = chunk_paragraphs(all_texts)
    summaries = []

    # Summarize each chunk
    for idx, chunk in enumerate(text_chunks):
        chunk_text = "\n".join(chunk)
        prompt = map_prompt_template.format(text=chunk_text)
        print(f"🧠 Summarizing chunk {idx+1}/{len(text_chunks)}...")
        summary = summarize_with_model(prompt)
        if summary:
            summaries.append(summary)

    # Final summary
    final_prompt = map_prompt_template.format(text="\n".join(summaries))
    print("🧠 Generating final summary...")
    final_summary = summarize_with_model(final_prompt)

    if not final_summary:
        print(f"❌ Final summarization failed for {folder_name}")
        continue

    print("✅ Final summary ready!")

    # === Save to TXT ===
    txt_output_path = os.path.join(output_root, f"{folder_name}_summary.txt")
    try:
        with open(txt_output_path, "w", encoding="utf-8") as f:
            f.write(final_summary)
        print(f"📄 Summary TXT saved: {txt_output_path}")
    except Exception as e:
        print(f"❌ Failed to write TXT for {folder_name}: {e}")

# # === Clear intermediate directory ===
# print(f"\n🧹 Cleaning up intermediate folder: {intermediate_root}")
# try:
#     for item in os.listdir(intermediate_root):
#         item_path = os.path.join(intermediate_root, item)
#         if os.path.isdir(item_path):
#             shutil.rmtree(item_path)
#         else:
#             os.remove(item_path)
#     print("✅ Intermediate folder cleared.")
# except Exception as e:
#     print(f"❌ Failed to clear intermediate folder: {e}")
