import os
import matplotlib.pyplot as plt

def save_eda_plots(df, out_dir="outputs/plots"):
    os.makedirs(out_dir, exist_ok=True)

    # Content length histogram
    plt.figure(figsize=(8, 5))
    df['content_len'].hist(bins=50)
    plt.title("Distribution of Content Length (words)")
    plt.xlabel("Word count")
    plt.ylabel("Frequency")
    plt.savefig(os.path.join(out_dir, "content_length_hist.png"))
    plt.close()

    # Title length histogram
    plt.figure(figsize=(8, 5))
    df['title_len'].hist(bins=30)
    plt.title("Distribution of Title Length (words)")
    plt.xlabel("Word count")
    plt.ylabel("Frequency")
    plt.savefig(os.path.join(out_dir, "title_length_hist.png"))
    plt.close()

    # Top languages (requires column `language_final`)
    if 'language_final' in df.columns:
        plt.figure(figsize=(8, 5))
        df['language_final'].value_counts().head(10).plot(kind='bar')
        plt.title("Top 10 Detected Languages")
        plt.xlabel("Language code")
        plt.ylabel("Count")
        plt.savefig(os.path.join(out_dir, "top_languages.png"))
        plt.close()
