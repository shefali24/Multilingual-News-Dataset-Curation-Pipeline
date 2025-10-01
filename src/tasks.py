import os
import json
from dateutil import parser

##   duplicates ##
def task_find_duplicates(df, subset=['title', 'content']):
    before = len(df)
    dup_mask = df.duplicated(subset=subset, keep='first')
    dup_count = int(dup_mask.sum())
    return {
        'task': 'duplicates',
        'before_rows': before,
        'duplicates_found': dup_count,
        'after_rows': before - dup_count,
        'dropped': dup_count
    }, dup_mask


## Missing values ##
def task_missing_values(df, cols=['title', 'content']):
    missing_summary = {
        c: int(df[c].isna().sum() + (df[c] == "" if c in df.columns else 0).sum())
        for c in cols
    }
    return {
        'task': 'missing_values',
        'total_rows': len(df),
        'missing_per_column': missing_summary
    }


# Name order inconsistencies ##
def task_name_order(df, column="author"):
    if column not in df.columns:
        return {"task": "name_order", "status": "skipped (no column)"}
    issues = []
    for i, name in df[column].dropna().items():
        parts = name.strip().split()
        if len(parts) == 1:  # mononym
            issues.append((i, name, "mononym"))
        elif len(parts) > 3:  # suspiciously long
            issues.append((i, name, "unusual length"))
    return {
        "task": "name_order",
        "issues_found": len(issues),
        "examples": issues[:10]
    }


# Date format inconsistencies
def task_date_format(df, column="date"):
    if column not in df.columns:
        return {"task": "date_format", "status": "skipped (no column)"}
    inconsistent = []
    for i, d in df[column].dropna().items():
        try:
            parsed = parser.parse(d, dayfirst=True)
            alt = parser.parse(d, dayfirst=False)
            if parsed != alt:  # ambiguous date
                inconsistent.append((i, d, str(parsed), str(alt)))
        except Exception:
            continue
    return {
        "task": "date_format",
        "ambiguous_count": len(inconsistent),
        "examples": inconsistent[:10]
    }


# Task Runner
def run_tasks(df, task_order, actions=None, log_path="outputs/task_report.json"):
    if actions is None:
        actions = {}
    report = {'task_order': task_order, 'tasks': []}
    working_df = df.copy()
    for t in task_order:
        if t == 'duplicates':
            info, dup_mask = task_find_duplicates(working_df)
            if actions.get('duplicates', 'report') == 'drop':
                working_df = working_df[~dup_mask].reset_index(drop=True)
            report['tasks'].append(info)
        elif t == 'missing_values':
            info = task_missing_values(working_df)
            if actions.get('missing_values', 'report') == 'drop':
                working_df = working_df.dropna(subset=['title', 'content']).reset_index(drop=True)
            report['tasks'].append(info)
        elif t == 'name_order':
            info = task_name_order(working_df)
            report['tasks'].append(info)
        elif t == 'date_format':
            info = task_date_format(working_df)
            report['tasks'].append(info)

    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    return working_df
