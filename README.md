## Run

    pip install -r requirements.txt
    streamlit run app.py

The first run downloads the model, so it needs internet.

## How it works

- Sentence embeddings (all-MiniLM-L6-v2) and cosine similarity
- Keyword matching against a skill list in `matcher.py`

## Limitations

- The similarity score is not a hiring or ATS score.
- Only listed skills are detected, and synonyms are missed.
- The model reads only the beginning of long documents.
- Scanned PDFs are not supported.
