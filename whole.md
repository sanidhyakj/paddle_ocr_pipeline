╔══════════════════════════════════════════════════════════════════════════════╗
║                    📄 COMPLETE PDF PROCESSING PIPELINE                       ║
║                        Documentation & User Guide                            ║
╚══════════════════════════════════════════════════════════════════════════════╝

▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
                            **PIPELINE OVERVIEW**
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓

    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
    │   STAGE 1   │───▶│   STAGE 2   │───▶│   STAGE 3   │───▶│   STAGE 4   │
    │  Document   │    │  Filename   │    │  PDF → IMG  │    │    OCR      │
    │ Conversion  │    │  Renaming   │    │ Conversion  │    │ Processing  │
    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                      │
                                                                      ▼
    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
    │   STAGE 7   │◀───│   STAGE 6   │◀───│   STAGE 5   │◀───│   STAGE 4   │
    │    Final    │    │ Translation │    │ Translation │    │ Processing  │
    │  Summaries  │    │             │    │             │    │             │
    │  (if want)  │    │  Renderer   │    │  Pipeline   │    │             │
    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘

═══════════════════════════════════════════════════════════════════════════════

🎯 WHAT THIS WHOLE PIPELINE DOES:
───────────────────────────
✓ Converts ANY document type to PDF
✓ Renames Chinese PDF filenames to English
✓ Extracts text using advanced OCR
✓ Translates Chinese content to English
✓ Creates professional translated PDFs
✓ Generates intelligent summaries
✓ Maintains original document layout

██████████████████████████████████████████████████████████████████████████████
                      📋 STAGE 1: DOCUMENT CONVERTER
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Transform various document formats into standardized PDFs while preserving
   directory structure and handling batch processing efficiently.

📁 SUPPORTED FILE TYPES:
┌─────────────────┬──────────────────────────────────────────────────────────┐
│   CATEGORY      │                    FILE EXTENSIONS                       │
├─────────────────┼──────────────────────────────────────────────────────────┤
│ Word Documents  │  .doc • .docx • .odt • .rtf                              │
│ Spreadsheets    │  .xls • .xlsx • .ods • .csv                              │
│ Presentations   │  .ppt • .pptx • .odp                                     │
│ Images          │  .png • .jpg • .jpeg • .bmp • .tiff                      │
│ Archives        │  .zip (automatically extracted)                          │
│ PDFs            │  .pdf (validated and copied)                             │
└─────────────────┴──────────────────────────────────────────────────────────┘
For ZIP files, it extracts all files directly inside the ZIP (ignoring any subfolders) into the same parent directory,
then deletes the ZIP folder. It avoids potential errors and does not process any nested folders within the ZIP.
⚙️ HOW IT WORKS:
   1️⃣ SCAN → Traverses input directory recursively
   2️⃣ CLASSIFY → Identifies file types automatically  
   3️⃣ CONVERT → Uses LibreOffice headless mode
   4️⃣ VALIDATE → Ensures PDF integrity with PyPDF2
   5️⃣ ORGANIZE → Preserves original folder structure

██████████████████████████████████████████████████████████████████████████████
       🏷️ STAGE 2: FILENAME RENAMING (rename_chinese_pdfs.py)
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Scan folders for PDF files with Chinese filenames, translate those filenames
   into clear English using an API, and rename the files accordingly.
   Handles batch processing with multithreading for efficiency.

🔄 HOW IT WORKS:

   📋 SETUP AND CONFIGURATION:
      → Sets up API details (URL, key, model, token limit) for translation
      → Defines a slugify function to clean and format English filenames
      → Removes special characters, replaces spaces with underscores
      → Limits filename length for compatibility

   🌐 FILENAME TRANSLATION PROCESS:
      → The translate_filename(name) function:
         • Sends a prompt to the API to translate the Chinese filename
         • Receives the translated name and cleans it up using slugify
         • Handles errors and returns None if translation fails

   🔄 RENAMING WORKFLOW:
      → The rename_pdf(file_path) function:
         • Checks if the file is a PDF
         • Extracts the base name (without extension)
         • Translates the base name to English
         • Builds the new filename and checks if it already exists
         • If a file with the new name exists, appends a number to avoid overwriting
         • Renames the file and prints a status message

   ⚡ BATCH PROCESSING:
      → The process_path(input_path, max_workers=20) function:
         • If the input is a single PDF, renames it
         • If the input is a folder, collects all PDF files
         • Renames them in parallel using a thread pool (default 20 threads)
         • Prints the number of files found and status messages for each rename
         • Handles invalid paths

🎯 KEY FEATURES:
   ✅ Recursively processes nested directories
   ✅ Avoids overwriting existing files
   ✅ Multithreaded processing for speed
   ✅ Error handling and retry mechanisms
   ✅ Clean filename formatting (underscores, length limits)

██████████████████████████████████████████████████████████████████████████████
                     🖼️ STAGE 3: PDF TO IMAGE CONVERTER
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Convert PDF pages into high-resolution images optimized for OCR processing,
   then recreate as "scanned" PDFs for consistent processing.

🎮 PROCESSING MODES:

   🔸 SINGLE PDF MODE:
      → Input: One PDF file path
      → Output: Dedicated folder with images + scanned PDF
      → Best for: Individual document processing

   🔸 FOLDER MODE:
      → Input: Directory containing multiple PDFs
      → Output: Organized subfolders for each PDF
      → Best for: Batch processing workflows

📂 OUTPUT STRUCTURE:
   outpdf/
   ├── 📁 document1/
   │   ├── 🖼️ page_1.png
   │   ├── 🖼️ page_2.png
   │   └── 📄 document1_scanned.pdf
   └── 📁 document2/
       ├── 🖼️ page_1.png
       └── 📄 document2_scanned.pdf

██████████████████████████████████████████████████████████████████████████████
                            🔍 STAGE 4: OCR PROCESSING
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Extract text from images using OCR technology, providing
   both visual annotations and structured data for downstream processing.

🧠 OCR ENGINE CONFIGURATION:
   ┌─────────────────────┬──────────────────────────────────────────────────┐
   │   COMPONENT         │                   SETTING                        │
   ├─────────────────────┼──────────────────────────────────────────────────┤
   │ Detection Model     │  PP-OCRv5_mobile_det (latest)                    │
   │ Recognition Model   │  PP-OCRv5_mobile_rec (optimized)                 │
   │ Orientation Class   │  ✅ ENABLED (auto-rotation)                      │
   │ Document Unwarping  │  ❌ DISABLED (stability)                         │
   │ Textline Orient     │  ❌ DISABLED (consistency)                       │
   └─────────────────────┴──────────────────────────────────────────────────┘

📤 OUTPUT FILES (per image):
   🎨 page_1_res.png ────── Annotated image with bounding boxes
   📊 page_1_res.json ───── Structured OCR data

📋 JSON DATA STRUCTURE:
   {
     "text": "Extracted text content",
     "bbox": [[x1,y1], [x2,y2], [x3,y3], [x4,y4]],
     "confidence": 0.95,
     "char_details": [...]
   }

██████████████████████████████████████████████████████████████████████████████
                           🌐 STAGE 5: TRANSLATION PIPELINE
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Intelligently detect paragraph structure, translate Chinese content to
   English, and preserve spatial layout for accurate rendering.

🤖 AI TRANSLATION SYSTEM:
   ┌─────────────────────────────────────────────────────────────────────────┐
   │ • Custom LLM Endpoint: OpenAI-compatible API                            │
   │ • Language Detection:  Chinese character recognition                    │
   │ • Prompt Engineering:  Optimized for accuracy                           │
   │ • Error Recovery: Robust retry mechanisms                               │
   └─────────────────────────────────────────────────────────────────────────┘

🧩 INTELLIGENT PARAGRAPH DETECTION:
   
   Algorithm analyzes OCR lines using:
   
    VERTICAL SPACING ────── Detects natural paragraph breaks
    HORIZONTAL ALIGNMENT ── Identifies indentation patterns  
    LAYOUT PRESERVATION ─── Maintains spatial relationships

🔄 PROCESSING WORKFLOW:
   
   📥 INPUT ──┐
              ├─ Load OCR JSON files
              ├─ Extract text + coordinates
              ├─ Detect Chinese content
              └─ Group into paragraphs
                        │
   🔄 PROCESS ┐         ▼
              ├─ Send to translation API
              ├─ Preserve layout data
              └─ Quality validation
                        │
   📤 OUTPUT ─┘         ▼
              └─ Save *_paragraphs.json

██████████████████████████████████████████████████████████████████████████████
                  🎨 STAGE 6: TRANSLATION RENDERER
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Render translated text onto original images with pixel-perfect positioning,
   creating professional translated PDFs with preserved layouts.

🎨 ADVANCED RENDERING ENGINE:
   
   ┌─ DYNAMIC TEXT FITTING ─────────────────────────────────────────────────┐
   │  ✓ Auto font-size adjustment                                           │
   │  ✓ Intelligent word wrapping                                           │
   │  ✓ Overflow handling                                                   │
   │  ✓ Multi-language support                                              │
   └────────────────────────────────────────────────────────────────────────┘
   
   ┌─ SPATIAL ACCURACY ─────────────────────────────────────────────────────┐
   │  ✓ OCR coordinate mapping                                              │
   │  ✓ Layout structure preservation                                       │
   │  ✓ Professional appearance                                             │
   │  ✓ Quality control systems                                             │
   └────────────────────────────────────────────────────────────────────────┘

⚡ RENDERING PROCESS:
   
   1️⃣ ORGANIZE ─── Sort files by page number
   2️⃣ LOAD ────── Create editable image copies  
   3️⃣ RENDER ──── Overlay translations with backgrounds
   4️⃣ COMPILE ─── Combine pages into final PDF

██████████████████████████████████████████████████████████████████████████████
                          📄 STAGE 7: SMART SUMMARIZATION
██████████████████████████████████████████████████████████████████████████████

🎯 PURPOSE:
   Generate summaries using language models, producing
   professional PDF reports with customizable length and formatting.

🧠 AI SUMMARIZATION ARCHITECTURE:

   ┌─ TOKEN MANAGEMENT ─────────────────────────────────────────────────────┐
   │  • Smart chunking for model limits                                     │
   │  • Model-specific tokenizer usage                                      │
   │  • Optimal batch processing                                            │
   └────────────────────────────────────────────────────────────────────────┘
   
   ┌─ MULTI-STAGE PROCESSING ──────────────────────────────────────────────┐
   │  • Chunk-level summarization                                          │
   │  • Final summary generation                                           │
   │  • Quality validation                                                 │
   └───────────────────────────────────────────────────────────────────────┘

📊 CUSTOMIZATION OPTIONS:
   
   📝 SUMMARY LENGTH ──── User-defined word limits
   🤖 MODEL SELECTION ─── Various LLM endpoints
   🎨 PDF FORMATTING ──── Professional styling
   ⚡ BATCH PROCESSING ── Multiple documents

═══════════════════════════════════════════════════════════════════════════════
                                  🚀 QUICK START GUIDE
═══════════════════════════════════════════════════════════════════════════════

📋 BASIC WORKFLOW:
📘 Usage Instructions


**For step 1 and 2 in one go you can run preprocessing.py**
The `preprocessing.py` script prepares your files for the translation pipeline.

It automates two key pre-processing steps:
    Runs convert.py to convert non-PDF files into PDFs.
    Runs rename_chinese_pdfs.py to rename Chinese filenames to English.

📌 Note:
    You must provide the input folder path.
    You have to create a new folder where the processed (input-ready) PDFs will be saved — these will be used as input for the main pipeline (ask.py).


**Step 1: convert.py**
------------------
In the `convert.py` script, there are two main directory paths to set:


    input_dir = "/home/user/Desktop/paddle_ocr_pipeline/cn_data"
    output_dir = "/home/user/Desktop/paddle_ocr_pipeline/cn_data_translated"



- `input_dir` should point to the folder that contains the original files (usually in Chinese) that you want to process.
- You need to create a new, empty folder and use its path as `output_dir`. This folder will store the processed and translated files.

✔️ Tip: Make sure the `output_dir` is empty before you run the script, so old files don’t interfere.

**Step 2: rename_chinese_pdfs.py**
------------------------------
    input_path = "/home/user/Desktop/paddle_ocr_pipeline/cn_data_translated"

- This `input_path` should be exactly the same as the `output_dir` used in `convert.py`.
- This script will rename all the translated PDF files to appropriate names.
- These renamed files will remain in the same folder.

✔️ Tip: Run this only after all PDFs have been translated and saved in `cn_data_translated`.


**To execute all steps in one go, simply run ask.py.** 
`ask.py – Explanation of Workflow`

Overview:
The ask.py script serves as a controller for your complete PDF translation workflow. 
It executes each step in a specific sequence, managing all pre-processing, OCR, translation, and summarization tasks.

    Purpose: Automates the full PDF translation workflow — from raw scanned PDFs to translated (and optionally summarized) output.
        Main Pipeline

            scanningpdf.py: Converts PDFs to images.
            ocr.py: Extracts text using OCR.
            translation.py: Translates text to English.
            pagecombine.py: Adds translated text to images.
            vertical.py: Crops pages vertically.
            summary.py: For summarization.

    Execution:
        Uses subprocess to run each script.
        Stops if any step fails.
        Starts with main() when run directly.

Conclusion: Centralized controller to run the entire translation pipeline, with error handling and optional summary generation.
Use Case:
Ideal for automating a scan-based PDF translation project with minimal manual oversight.
It ensures that all required scripts are run in the proper order and provides feedback at each step.



Step 3: scanningpdf.py
----------------------
- When you run this script, it will ask you to enter:
    - Either the path to a single translated PDF, or
    - The path to a folder that contains many translated PDFs (e.g., `cn_data_translated`)

         `Don't forget to update the path (it should point to the intermediate directory).`

- You also need to create a new output folder before running this.
  This new folder will be used to store:
    - Individual scanned images of each PDF page, and
    - A new PDF combining those scanned pages.

✔️ Tip: This new output folder acts like a middle step for the next translation process.

Step 4: translation.py
----------------------
- This script looks into the output folder generated by `scanningpdf.py`.
- It processes the `.json` files created during OCR and adds paragraph-level translations.
- It will create `paragraph.json` files for each page which contain translated text.

✔️ Tip: Make sure all necessary `.json` files are present in the folder before running this.
`Don't forget to update the path (it should point to the intermediate directory).`

Step 5: pagecombine.py
-------------------
- This script takes the `paragraph.json` files and uses them to render the final output.
- It needs a new output folder where all the final translated pages will be saved.

✔️ Tip: You must create this new output folder and tell the script where to save the results.
`Don't forget to update the path (it should point to the intermediate directory).`

Step 6: vertical.py
-------------------
- In this script, set the input directory to the same folder used for output in `pagecombine.py`.
- It will replace and finalize the OCR+translation results by combining them, keeping the folder structure and naming similar to the original PDFs.

Step 7: summary.py
-------------------
- Set the input directory to the same folder used as the intermediate directory.
- Set the output directory to match the one used in vertical.py.

Step 8: final_output.py
-------------------
Here is a clearer and more polished version:
This script moves all files from the final output folder (`/output`) to a new folder (`/Translated_and_summary`), which serves as a centralized location for storing the translated and summarized files.
This approach improves reusability by clearing the output folder after each run, preventing accidental overwriting or corruption of existing files.
The script takes the output folder path as input, and you have to create the `/Translated_and_summary` folder if it does not already exist.
It also ensures that only files (not directories) are moved, helping keep the pipeline clean, organized, and easier to manage.




✔️ Final Tip: Ensure all folder paths are correctly set before running each script, and keep intermediate/final outputs organized in clearly named folders.











