# Resume Analyzer 📄

A Python application that analyzes how well a resume matches a job description using NLP and machine learning techniques.

## Features

- **PDF Resume Parsing**: Extract text from PDF resume files
- **Text Preprocessing**: Clean and normalize text data
- **Skill Extraction**: Identify skills in resume and job description
- **Similarity Analysis**: Calculate resume-to-job-description match using TF-IDF
- **Interactive Streamlit UI**: User-friendly web interface for analysis
- **Comprehensive Results**: Matched skills, missing skills, and similarity scores

## Project Structure

```
resume-analyzer/
├── app.py                  # Streamlit UI
├── main.py                 # Core pipeline controller
├── models/
│   └── similarity.py       # TF-IDF + similarity logic
├── utils/
│   ├── parser.py           # PDF text extraction
│   ├── preprocess.py       # Text cleaning
│   └── skills.py           # Skill extraction logic
├── data/
│   ├── sample_jd.txt       # Sample job description
│   └── skills_list.txt     # Predefined skills list
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd resume-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download NLTK data (required for text processing):
```bash
python -m nltk.downloader stopwords punkt
```

## Usage

### Run the Streamlit App

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

### Usage Instructions

1. Upload a resume (PDF format)
2. Upload a job description (TXT format)
3. View the analysis results:
   - Similarity score between resume and job description
   - Matched skills count
   - Missing skills count
   - Detailed skill comparison

## How It Works

### Processing Pipeline

```
Resume PDF → Extract Text → Clean → Extract Skills
                ↓                          ↓
            Job Description/Skills -------┘
                                          ↓
                            Compare with Job Description
                                          ↓
                            Compute Similarity Score
                                          ↓
                            Output Insights & Analysis
```

### Detailed Flow

1. **Text Extraction** (`utils/parser.py`)
   - Extracts text from PDF resume using PyPDF2
   - Processes page-by-page or full document

2. **Text Preprocessing** (`utils/preprocess.py`)
   - Converts text to lowercase
   - Removes URLs, special characters, and digits
   - Removes extra whitespace
   - Optional stopword removal and tokenization

3. **Skill Extraction** (`utils/skills.py`)
   - Compares text against predefined skills list
   - Identifies matching technical and soft skills
   - Case-insensitive matching

4. **Similarity Analysis** (`models/similarity.py`)
   - Uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization
   - Calculates cosine similarity between resume and job description
   - Returns similarity score (0-1 range, converted to percentage)

5. **Results Generation** (`main.py`)
   - Computes matched skills (intersection)
   - Identifies missing skills (job skills - resume skills)
   - Generates comprehensive analysis report

### Core Components

| Module | Purpose | Key Functions |
|--------|---------|----------------|
| `parser.py` | PDF text extraction | `extract_from_pdf()`, `extract_pages()` |
| `preprocess.py` | Text cleaning | `clean()`, `tokenize()`, `remove_stopwords()` |
| `skills.py` | Skill matching | `extract()`, `add_skill()` |
| `similarity.py` | Similarity scoring | `compare()`, `get_top_terms()` |
| `main.py` | Pipeline orchestration | `analyze()` |
| `app.py` | Streamlit UI | Web interface and user interaction |

## Sample Data

- `data/sample_jd.txt`: Example job description for testing
- `data/skills_list.txt`: Comprehensive list of technical skills

## Future Enhancements

- [ ] Support for DOCX resume format
- [ ] Advanced NLP with word embeddings (Word2Vec, BERT)
- [ ] Weighted skill importance
- [ ] Resume optimization recommendations
- [ ] Database integration for skill tracking
- [ ] Email result reports
- [ ] Resume template suggestions

## Requirements

- Python 3.8+
- Streamlit
- scikit-learn
- NLTK
- PyPDF2
- NumPy
- Pandas

## License

MIT License

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## Support

For issues and questions, please create an issue in the repository.
