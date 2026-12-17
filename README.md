# Natural Language Processing and Computer Vision Experiments

Practice notebooks and scripts covering text processing, word embeddings, classical computer vision, transformer-based vision models, and NumPy fundamentals.


## Getting Started

### Prerequisites

- Python 3.9 or higher
- An internet connection for web scraping and for downloading pretrained models

### Installation

```bash
git clone https://github.com/Vaibhav-S-Gowda/nlp-vision-experiments.git
cd nlp-vision-experiments

python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux / macOS

pip install jupyter numpy pandas openpyxl matplotlib requests beautifulsoup4 \
    nltk spacy scikit-learn gensim torch torchvision transformers timm \
    opencv-python pillow

python -m spacy download en_core_web_sm
python -m nltk.downloader punkt punkt_tab brown
```

On Windows Command Prompt or PowerShell, enter the `pip install` command on a single line without the backslash.

### Usage

```bash
jupyter notebook
```

To run a standalone script:

```bash
python "Unit-01/NLP and Preprocessing techniques/01-Python-basics-for-text/14-mini-nlp-program.py"
```

## Note on File Paths

Several notebooks load images, videos, or data files from local Windows paths. Update these paths to point to your own files before running them. Sample data for Unit 01 is available in [Unit-01/Experiential Learning/data](Unit-01/Experiential%20Learning/data); the images and video used in Units 03 and 04 are not included.

## Tech Stack

- **Language:** Python
- **NLP:** spaCy, NLTK, Gensim, scikit-learn, Hugging Face Transformers
- **Computer vision:** OpenCV, Pillow, PyTorch, torchvision, timm
- **Data and utilities:** NumPy, pandas, Matplotlib, Requests, Beautiful Soup
