"""Reproduce the fictional report's time window and headline grouping offline."""

import csv
from datetime import datetime, timedelta
from pathlib import Path
import re
import unicodedata


def comparable_title(title):
    folded = unicodedata.normalize("NFKC", title).lower()
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", folded)


def similar_titles(left, right):
    """An extract of Radar's containment and character-bigram comparison."""
    a = comparable_title(left)
    b = comparable_title(right)
    if not a or not b:
        return False
    if a == b or (min(len(a), len(b)) >= 12 and (a in b or b in a)):
        return True
    left_pairs = set(zip(a, a[1:]))
    right_pairs = set(zip(b, b[1:]))
    union = left_pairs | right_pairs
    return bool(union) and len(left_pairs & right_pairs) / len(union) > 0.48


def group_recent(rows, cutoff):
    start = cutoff - timedelta(hours=48)
    groups = []
    for row in rows:
        published = datetime.fromisoformat(row["published_at"])
        if not start <= published <= cutoff:
            continue
        for group in groups:
            if similar_titles(group[0]["title"], row["title"]):
                group.append(row)
                break
        else:
            groups.append([row])
    return groups


def sample_groups():
    cutoff = datetime.fromisoformat("2026-06-12T09:00:00+08:00")
    with Path(__file__).with_name("sample-news.csv").open(encoding="utf-8", newline="") as source:
        return group_recent(csv.DictReader(source), cutoff)


if __name__ == "__main__":
    for event in sample_groups():
        print(", ".join(article["id"] for article in event))
