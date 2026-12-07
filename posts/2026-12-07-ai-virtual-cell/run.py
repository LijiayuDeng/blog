"""Count words and verbs in Bunne et al. (2024), "How to build the virtual cell with
artificial intelligence: Priorities and opportunities", Cell 187(25):7045-7063.

Run once, from the top folder of the blog:

    .venv\\Scripts\\python.exe posts/2026-12-07-ai-virtual-cell/run.py

Reads   _papers/bunne2024virtualcell/paper.pdf
        The published PDF, 19 pages. It is not stored in this repository. The article
        is open access (CC BY 4.0): https://doi.org/10.1016/j.cell.2024.11.015
Writes  results/modal_verbs.csv   how often each modal verb appears
        results/we_verbs.csv      how often "we" is followed by a claim verb
        results/summary.csv       totals, and the versions used for this run

What is counted: all text from the heading INTRODUCTION to the heading ACKNOWLEDGMENTS.
That includes the three boxes and the two figure captions. It leaves out the title, the
author list, the summary, the page headers and footers, and the references.

Nothing here is random, so there is no seed to fix.
"""

import csv
import hashlib
import platform
import re
import unicodedata
from pathlib import Path

import pypdf

HERE = Path(__file__).resolve().parent
PDF = HERE.parents[1] / "_papers" / "bunne2024virtualcell" / "paper.pdf"
OUT = HERE / "results"

MODALS = ["can", "will", "could", "should", "may", "would", "must", "might"]

# "we show" reports a result; "we argue" states a view.
WE_VERBS = {
    "result": ["show", "demonstrate", "find", "found", "observe", "report", "measure", "prove"],
    "view": ["argue", "believe", "posit", "envision", "foresee", "expect", "suggest", "advocate"],
}

# Text printed on every page that is not part of the article.
FURNITURE = [
    r"Cell 187, December 12, 2024 . 2024 The Authors\. Published by Elsevier Inc\.",
    r"\((?:Affiliations|Author list) continued on next page\)",
    r"This is an open access article under the CC BY license \(\S+\)\.",
    r"Cell 187, December 12, 2024",
    r"OPEN ACCESS",
    r"Leading Edge",
    r"\(Continued on next page\)",
]


def page_texts(pdf_path):
    reader = pypdf.PdfReader(str(pdf_path))
    return [page.extract_text() or "" for page in reader.pages]


def body_text(pages):
    """The article from INTRODUCTION to ACKNOWLEDGMENTS, as one clean string."""
    pages = list(pages)
    # Page 1 ends with the first thirty affiliations. In the extracted text they come
    # after the article text of that page. Drop them.
    pages[0] = pages[0][: pages[0].index("1Department of Computer Science")]
    # Page 2 carries the rest of the author list and the affiliations. In the extracted
    # text they come after the article text of that page: from the first continued
    # author name to the DOI line. Cut that block out.
    first_author, doi = "Jonah Cool,", "https://doi.org/10.1016/j.cell.2024.11.015"
    a, b = pages[1].index(first_author), pages[1].index(doi)
    pages[1] = pages[1][:a] + pages[1][b + len(doi):]
    text = "\n".join(pages)
    # The PDF stores "fi" and "fl" as single ligature characters. Turn them back into
    # two letters, otherwise "find" would never be found.
    text = unicodedata.normalize("NFKC", text)
    start = text.index("INTRODUCTION")
    end = text.index("ACKNOWLEDGMENTS")
    text = text[start:end]
    for pattern in FURNITURE:
        text = re.sub(pattern, " ", text)
    # Page numbers and the journal's "ll" logo, each alone on a line.
    text = re.sub(r"(?m)^\s*(\d{4}|ll|Perspective)\s*$", " ", text)
    # Words split across two lines by a hyphen.
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    return text


def count_words(text):
    return len(re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)*", text))


def main():
    OUT.mkdir(exist_ok=True)
    text = body_text(page_texts(PDF))
    low = text.lower()
    total = count_words(text)

    modal = {m: len(re.findall(rf"\b{m}\b", low)) for m in MODALS}
    with open(OUT / "modal_verbs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["verb", "count", "per_1000_words"])
        for m, n in sorted(modal.items(), key=lambda kv: -kv[1]):
            w.writerow([m, n, f"{1000 * n / total:.1f}"])

    # "we" + verb, allowing one word in between ("we now show", "we additionally suggest").
    with open(OUT / "we_verbs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["verb", "kind", "count"])
        for kind, verbs in WE_VERBS.items():
            for v in verbs:
                n = len(re.findall(rf"\bwe\s+(?:[a-z]+\s+)?{v}\b", low))
                w.writerow([v, kind, n])

    a = text.index("MODEL EVALUATION")
    b = text.index("INTERPRETABILITY AND INTERACTION")
    evaluation = count_words(text[a:b]) - 2  # minus the two words of the heading

    sha = hashlib.sha256(PDF.read_bytes()).hexdigest()
    summary = {
        "total_words": total,
        "modal_total": sum(modal.values()),
        "modal_per_1000_words": f"{1000 * sum(modal.values()) / total:.1f}",
        "evaluation_words": evaluation,
        "evaluation_share_percent": f"{100 * evaluation / total:.1f}",
        "pdf_pages": len(pypdf.PdfReader(str(PDF)).pages),
        "pdf_sha256": sha,
        "python": platform.python_version(),
        "pypdf": pypdf.__version__,
    }
    with open(OUT / "summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["key", "value"])
        w.writerows(summary.items())

    for k, v in summary.items():
        print(f"{k}: {v}")
    print(modal)


if __name__ == "__main__":
    main()
