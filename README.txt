TEYZIX Internship Task 1 - AI-Powered Document Summarization System

Short Description:
This project implements an AI-based document summarization system using Python.
It accepts text and PDF files, preprocesses text, and generates extractive summaries.

Instructions to Run:
1. Install dependencies: pip install -r requirements.txt
2. Run the script: python main.py
3. Place your input documents in 'sample_docs' folder.
4. Summaries will be saved in 'outputs' folder.

Dependencies:
- nltk
- spacy
- PyPDF2
- scikit-learn

Bonus Feature: Streamlit UI for live summarization can be activated by running:
    streamlit run main.py -- "streamlit"
This demonstrates the live browser summarization without adding extra files.
