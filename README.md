# Multilingual News Dataset Curation Pipeline

## Overview
This repository provides a framework for curating a multilingual news dataset and preparing it for downstream NLP tasks, such as **text summarization**.  
The pipeline transforms noisy scraped news data into a **clean, reproducible, and auditable dataset**.

---

## Features
- **Data Cleaning**
  - Remove duplicates  
  - Handle missing values  
  - Detect spelling inconsistencies  
  - Check for inconsistent name formats  
  - Identify ambiguous date formats  
- **Privacy Protection**
  - Mask emails, phone numbers, URLs, and IDs  
- **Language Detection**
  - Automatic language tagging (English, Hindi, Tamil, Odia, etc.)  
- **Summarization Dataset**
  - Creates train, validation, and test splits with `content → title` pairs  
- **EDA Outputs**
  - Histograms of content and title lengths  
  - Distribution of detected languages  
- **Export**
  - JSONL format for training NLP models  
  - Excel file with language counts and per-language samples for inspection  

---

## Repository Structure
```
dataset_pipeline/
│
├── data/                  # raw dataset (not tracked in Git)
│   └── indic_dataset_news.csv
│
├── outputs/               # generated outputs
│   ├── sum_train.jsonl
│   ├── sum_val.jsonl
│   ├── sum_test.jsonl
│   ├── task_report.json
│   ├── language_samples.xlsx
│   └── plots/
│       ├── content_length_hist.png
│       ├── title_length_hist.png
│       └── top_languages.png
│
├── src/                   # modular components
│   ├── mask_piiScript.py  # PII masking
│   ├── lang_Detect.py     # language detection
│   ├── tasks.py           # atomic tasks
│   ├── eda.py             # plotting functions
│   └── utils.py           # helper utilities
│
├── run_pipeline.py        # main pipeline script
├── requirements.txt
└── README.md
```

---

## Installation
```bash
# create environment
conda create -n dataset_env python=3.10 -y
conda activate dataset_env

# install dependencies
pip install -r requirements.txt
```

---

## Usage
Run the full pipeline:
```bash
python run_pipeline.py
```

This will:
1. Load the dataset from `data/`  
2. Apply PII masking  
3. Detect languages (sample-based)  
4. Run atomic data quality tasks  
5. Create summarization splits (train/val/test)  
6. Generate EDA plots  
7. Export results to JSONL and Excel  

---

## Outputs
- **sum_train.jsonl / sum_val.jsonl / sum_test.jsonl** → curated summarization datasets  
- **task_report.json** → log of all quality checks performed  
- **plots/** → histograms and top language distribution charts  
- **language_samples.xlsx** → Excel with language counts and per-language samples  

**Example JSONL record:**
```json
{
  "masked_content": "Samajwadi Party founder Mulayam Singh has been admitted to hospital.",
  "masked_title": "Mulayam Singh hospitalized",
  "language_final": "en"
}
```

---

## Conclusion
This pipeline demonstrates how to **curate noisy multilingual text data** into a structured, auditable dataset.  
It ensures **data quality, privacy, and reproducibility**, while producing a benchmark-ready resource for **summarization and multilingual NLP tasks**.
