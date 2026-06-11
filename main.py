import os
from sklearn.feature_extraction.text import TfidfVectorizer
from fpdf import FPDF

SAMPLE_DOCS_DIR = 'sample_docs'
OUTPUTS_DIR = 'outputs'
SUMMARY_SENTENCES = 3  # Number of sentences in summary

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
    words = text.split()
    words = [w.strip(".,!?;:()[]{}") for w in words if w not in STOPWORDS]
    return ' '.join(words)

def extractive_summary(text, n=SUMMARY_SENTENCES):
    sentences = [s.strip() for s in text.replace('\n',' ').split('.') if s.strip()]
    if len(sentences) <= n:
        return '. '.join(sentences)
    tfidf = TfidfVectorizer()
    X = tfidf.fit_transform(sentences)
    scores = X.sum(axis=1)
    scored_sentences = [(score, sentence) for score, sentence in zip(scores, sentences)]
    scored_sentences.sort(reverse=True)
    top_sentences = [sentence for score, sentence in scored_sentences[:n]]
    return '. '.join(top_sentences)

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
            
            # Preprocess text
            preprocessed = preprocess_text(text)
            
            # Generate summary
            summary = extractive_summary(preprocessed)
            
            # Save .txt summary
            txt_output_path = os.path.join(OUTPUTS_DIR, f'{os.path.splitext(file_name)[0]}_summary.txt')
            with open(txt_output_path, 'w', encoding='utf-8') as out_f:
                out_f.write(summary)
            
            # Save .pdf summary
            pdf_output_path = os.path.join(OUTPUTS_DIR, f'{os.path.splitext(file_name)[0]}_summary.pdf')
            save_pdf(summary, pdf_output_path)
            
            print(f'Summary generated: {txt_output_path} & {pdf_output_path}')

if __name__ == '__main__':
    main()
