import os
import shutil
import json

with open("config.json", "r") as f:
    config = json.load(f)

input_dir = config["final_output_dir"]
output_dir = config["translated_summary_dir"]
# etc.

def move_files(input_folder, output_folder):
    if not os.path.exists(input_folder):
        print(f"Input folder '{input_folder}' does not exist.")
        return

    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):
        source_path = os.path.join(input_folder, filename)
        destination_path = os.path.join(output_folder, filename)

        if os.path.isfile(source_path):
            shutil.move(source_path, destination_path)
            print(f"✅ Moved: {filename}")
        else:
            print(f"⚠️ Skipped (not a file): {filename}")

# Paths you provided

move_files(input_dir, output_dir)
