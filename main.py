import os
from fpdf import FPDF
from collections import Counter
import re

SAMPLE_DOCS_DIR = 'sample_docs'
OUTPUTS_DIR = 'outputs'
SUMMARY_SENTENCES = 1  # Number of sentences in summary

STOPWORDS = set([
    'i','me','my','myself','we','our','ours','ourselves','you','your','yours',
    'yourself','yourselves','he','him','his','himself','she','her','hers','herself',
    'it','its','itself','they','them','their','theirs','themselves','what','which',
    'who','whom','this','that','these','those','am','is','are','was','were','be','been',
    'being','have','has','had','having','do','does','did','doing','a','an','the','and',
    'but','if','or','because','as','until','while','of','at','by','for','with','about',
    'against','between','into','through','during','before','after','above','below','to',
    'from','up','down','in','out','on','off','over','under','again','further','then',
    'once','here','there','when','where','why','how','all','any','both','each','few',
    'more','most','other','some','such','no','nor','not','only','own','same','so','than',
    'too','very','can','will','just','don','should','now'
])

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    words = [w for w in words if w not in STOPWORDS]
    return words

def extractive_summary(text, n=SUMMARY_SENTENCES):
    sentences = [s.strip() for s in re.split(r'(?<=[.!?]) +', text) if s.strip()]
    if len(sentences) <= n:
        return ' '.join(sentences)

    words = preprocess_text(text)
    freq = Counter(words)

    sentence_scores = []
    for sentence in sentences:
        sentence_words = [w.lower() for w in re.findall(r'\w+', sentence)]
        score = sum(freq.get(w, 0) for w in sentence_words)
        sentence_scores.append((score, sentence))

    top_sentences = [s for score, s in sorted(sentence_scores, reverse=True)[:n]]
    return ' '.join(top_sentences)

def save_pdf(summary_text, output_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)
    for line in summary_text.split("\n"):
        pdf.multi_cell(0, 8, line)
    pdf.output(output_path)

def main():
    if not os.path.exists(OUTPUTS_DIR):
        os.makedirs(OUTPUTS_DIR)

    for file_name in os.listdir(SAMPLE_DOCS_DIR):
        file_path = os.path.join(SAMPLE_DOCS_DIR, file_name)
        if file_name.endswith('.txt'):
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()

            summary = extractive_summary(text)

            txt_output_path = os.path.join(OUTPUTS_DIR, f'{os.path.splitext(file_name)[0]}_summary.txt')
            with open(txt_output_path, 'w', encoding='utf-8') as out_f:
                out_f.write(summary)

            pdf_output_path = os.path.join(OUTPUTS_DIR, f'{os.path.splitext(file_name)[0]}_summary.pdf')
            save_pdf(summary, pdf_output_path)

            print(f'Summary generated: {txt_output_path} & {pdf_output_path}')

if __name__ == '__main__':
    main()

    # At the bottom of main.py

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "streamlit":
        import streamlit as st

        st.title("Live Document Summarizer")

        uploaded_file = st.file_uploader("Upload a text file", type="txt")
        summary_length = st.number_input("Number of summary sentences", min_value=1, max_value=10, value=3)

        if uploaded_file:
            text = uploaded_file.read().decode("utf-8")
            summary = extractive_summary(text, n=summary_length)

            st.subheader("Original Text")
            st.write(text)

            st.subheader("Summary")
            st.write(summary)
    else:
        main()