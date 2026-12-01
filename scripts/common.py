"""Shared paths, field lists and helpers for the repository scripts."""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
VOCAB = DATA / "vocab"
DOCS = ROOT / "docs"

PAPER_FIELDS = [
    "citekey", "role", "status", "exclusion", "name", "title", "authors",
    "year", "venue", "doi", "arxiv", "url", "code", "line", "component", "family",
    "family_secondary", "modality", "summary", "in_paper", "paper_sections", "added",
]
ROLES = ["method", "survey", "resource", "background"]


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})


def split(value):
    return [v.strip() for v in (value or "").split(";") if v.strip()]


def load_config():
    return json.loads((ROOT / "config.json").read_text(encoding="utf-8"))


def link(p):
    """DOI first, then the publisher or proceedings page, then arXiv."""
    if p.get("doi"):
        return "https://doi.org/" + p["doi"]
    if p.get("url"):
        return p["url"]
    if p.get("arxiv"):
        return "https://arxiv.org/abs/" + p["arxiv"]
    return ""


ACCENTS = {"'": "́", "`": "̀", "^": "̂", '"': "̈",
           "~": "̃", "=": "̄", ".": "̇", "u": "̆",
           "v": "̌", "H": "̋", "c": "̧", "k": "̨"}
SPECIAL = {r"\o": "ø", r"\O": "Ø", r"\ss": "ß", r"\aa": "å", r"\AA": "Å",
           r"\ae": "æ", r"\AE": "Æ", r"\l": "ł", r"\L": "Ł", r"\i": "ı"}


def detex(s):
    s = s or ""
    for k, v in SPECIAL.items():
        s = re.sub(r"\{?" + re.escape(k) + r"(?![a-zA-Z])\}?", v, s)

    def acc(m):
        mark, ch = m.group(1), m.group(2)
        return unicodedata.normalize("NFC", ch + ACCENTS[mark])

    pat = r"\\([" + re.escape("'`^\"~=.") + r"]|[uvHck](?=[\s{]))\s*\{?\s*([A-Za-zı])\s*\}?"
    s = re.sub(pat, acc, s)
    s = s.replace("\\&", "&").replace("--", "-")
    s = re.sub(r"\\textregistered\s*", " ", s)
    s = re.sub(r"\\[A-Za-z]+\s*", "", s)
    s = re.sub(r"[{}]", "", s)
    return re.sub(r"\s+", " ", s).strip()
