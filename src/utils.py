import json

def save_jsonl(df, path, fields):
    with open(path, 'w', encoding='utf-8') as f:
        for _, row in df.iterrows():
            obj = {k: row[k] for k in fields if k in row}
            f.write(json.dumps(obj, ensure_ascii=False) + "\n")
