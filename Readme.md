⚠️ Python 3.12.3 is required. Please make sure it's installed before continuing.
📘 For full details, refer to whole.txt.

# Paddle OCR PDF Translation Pipeline

A comprehensive pipeline for processing scanned PDFs: converting them to images, extracting text with OCR, grouping and translating paragraphs, overlaying translations on images, and generating summaries.  
Designed for both single and batch PDF workflows, with a focus on Chinese-to-English translation.

🔧 Quick Setup & Execution Guide

    Extract testzip
    Unzip the archive and open the folder in your terminal or VS Code.

    Set Up the Environment
    Run the following commands:

# Step 1: Update packages and install Python essentials and folders
chmod +x run_pipeline.sh
./run_pipeline.sh


# Step 2: Create a virtual environment (adjust path if needed)
python3.12 -m venv env

# Step 3: Activate the environment
source env/bin/activate

# Step 4: Install required packages (ensure correct path to requirements.txt)
pip install -r requirements.txt


Pre-process (Optional)
If your documents are not already in PDF format, run:

python preprocessing.py

Run the preprocessing Pipeline
Once all documents are in PDF format, run:

python ask.py

    The script will guide you through the process.
    Translated PDFs and (optional) summaries will be saved in the output/ folder.



Note: The intermediate directory will be automatically cleared at the start of each fresh run.
This prevents leftover files from previous runs from interfering with the new process—especially since hardcoded suffixes are used for file identification, which could otherwise lead to conflicts.













👉 **FOR COMPLETE DETAILS, REFER TO `WHOLE.MD`**.

For convenience, the folders `outpdf`, `output`, and `Translated_and_summary` have already been created.
You can change these names or paths as needed.




{
  "_comment1": "Explanation of Folder Paths in the PaddleOCR PDF Translation Pipeline",

  "input_dir_of_raw_data": "/home/user/Desktop/paddle_ocr_pipeline/cn_data",
  "_comment2": "This is the input folder that contains the original PDF files that need to be translated. These PDFs are typically in a source language like Chinese. The pipeline will process these files using OCR and translation.",

  "output_dir_of_translated_named_pdfs": "/home/user/Desktop/paddle_ocr_pipeline/cn_data_translated",
  "_comment3": "This is the output folder where the translated name versions of the original PDFs will be saved. The translated PDFs will have the same names as the originals but with translated content.",

  "intermediate_dir": "/home/user/Desktop/paddle_ocr_pipeline/outpdf",
  "_comment4": "This folder stores intermediate outputs during the pipeline execution. For example, text extracted from PDFs before translation, or temporary files generated during processing.",

  "final_output_dir": "/home/user/Desktop/paddle_ocr_pipeline/output",
  "_comment5": "This is the folder where the final, fully processed PDFs are saved after all processing steps have been completed.",

  "translated_summary_dir": "/home/user/Desktop/paddle_ocr_pipeline/Translated_and_summary",
  "_comment6": "This folder stores the translated text summaries and final pdf generated from the documents."
}


**ALL PATHS CAN BE UPDATED IN CONFIG.JSON** 
