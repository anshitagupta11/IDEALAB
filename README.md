# GeneAI — AI-Powered DNA Research and Analysis Platform

> **Educational & Research-Support Prototype:** GeneAI helps biology students, biotechnology learners, and researchers explore DNA nucleotide composition, visualize base distributions, and read beginner-friendly explanations. It is **not** a medical diagnosis tool and does not predict health or detect genetic diseases. Please use **synthetic or public research DNA sequences only**.

## Folder Structure

```text
IDEA LAB/
├── app.py                              # Flask backend server & JSON API endpoints
├── requirements.txt                    # Python dependencies (Flask, Biopython)
├── README.md                           # Setup & usage guide
├── bioinformatics/
│   ├── __init__.py
│   ├── dna_analyzer.py                 # Biopython sequence parsing, strict ATGC validation & metrics
│   ├── ai_insights.py                  # Demo rule-based AI DNA Insights (clearly labeled as demo)
│   └── sample_sequences.py             # Synthetic & public research sample DNA sequences
├── samples/
│   └── synthetic_gfp_fragment.fasta    # Sample .fasta file for testing file uploads
├── templates/
│   └── index.html                      # GeneAI responsive web interface
├── static/
│   ├── css/
│   │   └── styles.css                  # White & deep navy theme with cyan, teal, and purple accents
│   └── js/
│       └── app.js                      # Frontend fetch integration & interactive Bar/Pie charts
├── tests/
│   └── test_dna_analyzer.py            # Unit & Flask endpoint tests
└── .vscode/
    └── launch.json                     # VS Code debug/run configuration for Flask
```

## How to Run Locally in VS Code

1. **Open the folder in VS Code**:
   - Select **File → Open Folder...** and open `IDEA LAB`.
2. **Open the integrated terminal** (`Ctrl + ~`) and install dependencies (if not already installed):
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. **Run the Flask backend**:
   - Option A (Terminal):
     ```powershell
     python app.py
     ```
   - Option B (VS Code Run & Debug):
     - Press `F5` and choose **"Run GeneAI Flask Server"** from `.vscode/launch.json`.
4. **Open GeneAI in your browser**:
   - Navigate to `http://127.0.0.1:5000`.
5. **Run automated tests**:
   ```powershell
   python -m unittest discover -s tests -v
   ```
