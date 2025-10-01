import os
import pandas as pd
from sklearn.model_selection import train_test_split
from tqdm import tqdm
import openpyxl
from src.mask_piiScript import mask_pii
from src.lang_detect import safe_detect   
from src.tasks import run_tasks
from src.eda import save_eda_plots
from src.utils import save_jsonl


def main():
    os.makedirs("outputs", exist_ok=True)

    # 1. Load dataset
    df = pd.read_csv(r"C:\Users\HP\dataset_pipeline\data\indic_dataset_news.csv")  
    df['title'] = df['title'].fillna("")
    df['content'] = df['long_description'].fillna(df['description']).fillna("")

    # 2. PII masking
    df['masked_title'] = df['title'].map(mask_pii)
    df['masked_content'] = df['content'].map(mask_pii)

    # 3. Language detection (sample 5000 rows only)
    tqdm.pandas()
    df['language_final'] = "unknown"
    sample_idx = df.sample(min(5000, len(df)), random_state=42).index
    print(f"Running language detection on {len(sample_idx)} sampled rows...")
    df.loc[sample_idx, 'language_final'] = df.loc[sample_idx, 'masked_content'].progress_map(safe_detect)

    # Print summary of detected languages
    print("\n Language detection summary (sampled rows):")
    print(df.loc[sample_idx, 'language_final'].value_counts().head(15))

    # 4. Length features
    df['title_len'] = df['masked_title'].str.split().str.len()
    df['content_len'] = df['masked_content'].str.split().str.len()

    # 5. Atomic tasks
    task_order = [
        'duplicates',
        'missing_values',
        'name_order',
        'date_format'
    ]
    actions = {'duplicates': 'drop', 'missing_values': 'report'}
    cleaned_df = run_tasks(df, task_order, actions, log_path="outputs/task_report.json")

    # 6. Filter for summarization dataset
    sum_df = cleaned_df[
        (cleaned_df['title_len'] > 2) &
        (cleaned_df['title_len'] <= 40) &
        (cleaned_df['content_len'] >= 40)
    ]

    # 7. Train/Val/Test split
    train, temp = train_test_split(sum_df, test_size=0.3, random_state=42)
    val, test = train_test_split(temp, test_size=0.5, random_state=42)

    save_jsonl(train, "outputs/sum_train.jsonl", ['masked_content', 'masked_title', 'language_final'])
    save_jsonl(val,   "outputs/sum_val.jsonl",   ['masked_content', 'masked_title', 'language_final'])
    save_jsonl(test,  "outputs/sum_test.jsonl",  ['masked_content', 'masked_title', 'language_final'])

    # 8. Save EDA plots
    save_eda_plots(cleaned_df, out_dir="outputs/plots")

    print("\n Pipeline complete. Outputs saved in outputs/")

    excel_out = "outputs/language_samples.xlsx"

    # --- Sheet 1: Language counts ---
    lang_counts = cleaned_df['language_final'].value_counts().reset_index()
    lang_counts.columns = ['language', 'count']

    # --- Sheet 2: Language samples ---
    sample_for_excel = cleaned_df.sample(min(1000, len(cleaned_df)), random_state=42)
    sample_for_excel = sample_for_excel.groupby("language_final").head(50)

    # Write to Excel with multiple sheets
    with pd.ExcelWriter(excel_out, engine="openpyxl") as writer:
        lang_counts.to_excel(writer, sheet_name="Language_Counts", index=False)
        sample_for_excel.to_excel(writer, sheet_name="Language_Samples", index=False)

    print(f"Excel file with language samples saved: {excel_out}")

    print("\n Pipeline complete. Outputs saved in outputs/")


if __name__ == "__main__":
    main()
