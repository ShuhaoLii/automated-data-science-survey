#!/usr/bin/env python3
"""Validate the data tables and generate README.md and docs/data.json.

    python scripts/build.py           validate and write both outputs
    python scripts/build.py --check   validate only

Edit the CSV files under data/ and config.json, never the generated files.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

FAMILY_ORDER = ["completion", "prediction", "deviation", "structure", "causality", "insight", "generation"]
LINE_ORDER = ["classical", "hybrid", "agent"]


def load():
    d = {
        "config": C.load_config(),
        "families": C.read_csv(C.VOCAB / "families.csv"),
        "mechanisms": C.read_csv(C.VOCAB / "mechanisms.csv"),
        "attributes": C.read_csv(C.VOCAB / "attributes.csv"),
        "lines": C.read_csv(C.VOCAB / "lines.csv"),
        "modalities": C.read_csv(C.VOCAB / "modalities.csv"),
        "exclusions": C.read_csv(C.VOCAB / "exclusion_codes.csv"),
        "papers": C.read_csv(C.DATA / "papers.csv"),
        "results": C.read_csv(C.DATA / "results.csv"),
        "survey_table": C.read_csv(C.DATA / "survey_table.csv"),
        "resource_groups": C.read_csv(C.DATA / "resource_groups.csv"),
    }
    return d


def validate(d):
    errors, warnings = [], []
    fam = {f["id"] for f in d["families"]}
    mech = {m["id"] for m in d["mechanisms"]}
    lines = {x["id"] for x in d["lines"]}
    mods = {m["id"] for m in d["modalities"]}
    excl = {e["code"] for e in d["exclusions"]}
    keys = Counter(p["citekey"] for p in d["papers"])
    for k, n in keys.items():
        if n > 1:
            errors.append(f"papers.csv: duplicate citekey {k}")
    by_key = {p["citekey"]: p for p in d["papers"]}

    for p in d["papers"]:
        k, role, status = p["citekey"], p["role"], p["status"]
        where = f"papers.csv {k}"
        if role not in C.ROLES:
            errors.append(f"{where}: role {role!r}")
        if status not in ("included", "excluded"):
            errors.append(f"{where}: status {status!r}")
        if status == "excluded" and p["exclusion"] not in excl:
            errors.append(f"{where}: exclusion code {p['exclusion']!r}")
        if p["family"] and p["family"] not in fam:
            errors.append(f"{where}: family {p['family']!r}")
        for f in C.split(p["family_secondary"]):
            if f not in fam:
                errors.append(f"{where}: secondary family {f!r}")
        if p["mechanism"] and p["mechanism"] not in mech:
            errors.append(f"{where}: mechanism {p['mechanism']!r}")
        if p["line"] and p["line"] not in lines:
            errors.append(f"{where}: line {p['line']!r}")
        if p["modality"] and p["modality"] not in mods:
            errors.append(f"{where}: modality {p['modality']!r}")
        if not re.fullmatch(r"\d{4}", p["year"] or ""):
            warnings.append(f"{where}: year {p['year']!r}")
        if role in ("method", "survey", "resource") and status == "included":
            for field in ("name", "summary"):
                if not p[field]:
                    errors.append(f"{where}: missing {field}")
        if role == "method" and status == "included":
            if not p["family"]:
                errors.append(f"{where}: missing family")
            if not p["line"]:
                errors.append(f"{where}: missing line")
            if not p["mechanism"]:
                warnings.append(f"{where}: no mechanism assigned")
            elif p["line"] in ("classical", "agent") and not p["mechanism"].startswith("4" if p["line"] == "classical" else "5"):
                errors.append(f"{where}: mechanism {p['mechanism']} does not belong to line {p['line']}")
        if role == "background" and not p["family"]:
            errors.append(f"{where}: background record without family")
        if not (p["added"] == "survey" or re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["added"] or "")):
            errors.append(f"{where}: added must be survey or a date YYYY-MM-DD, got {p['added']!r}")
        if len(p["summary"].split()) > 30:
            warnings.append(f"{where}: summary longer than 30 words")

    for r in d["results"]:
        if r["source"] not in by_key:
            errors.append(f"results.csv {r['result_id']}: unknown source {r['source']}")
        if r["family"] not in fam:
            errors.append(f"results.csv {r['result_id']}: family {r['family']!r}")
    for r in d["survey_table"]:
        for k in C.split(r["citekeys"]):
            if k not in by_key:
                errors.append(f"survey_table.csv row {r['row']}: unknown {k}")
    for r in d["resource_groups"]:
        for k in C.split(r["citekeys"]):
            if k not in by_key:
                errors.append(f"resource_groups.csv {r['id']}: unknown {k}")
        for f in C.split(r["families"]):
            if f not in fam:
                errors.append(f"resource_groups.csv {r['id']}: family {f!r}")

    cfg = d["config"]
    for field in ("authors", "paper_url", "literature_cutoff"):
        if not cfg.get(field):
            warnings.append(f"config.json: {field} is empty")
    if "OWNER" in cfg.get("repo_url", ""):
        warnings.append("config.json: repo_url and site_url still contain OWNER/REPO")
    return errors, warnings


def stats(d):
    P = d["papers"]
    inc = [p for p in P if p["status"] == "included"]
    methods = [p for p in inc if p["role"] == "method"]
    matrix = defaultdict(int)
    for p in methods:
        matrix[(p["family"], p["mechanism"] or "none")] += 1
    return {
        "methods": len(methods),
        "surveys": sum(p["role"] == "survey" for p in inc),
        "resources": sum(p["role"] == "resource" for p in inc),
        "background": sum(p["role"] == "background" for p in inc),
        "excluded_candidates": sum(p["status"] == "excluded" for p in P),
        "methods_by_line": dict(Counter(p["line"] for p in methods)),
        "methods_by_family": dict(Counter(p["family"] for p in methods)),
        "methods_with_link": sum(bool(C.link(p)) for p in methods),
        "family_by_mechanism": {f"{a}|{b}": n for (a, b), n in sorted(matrix.items())},
    }


# --------------------------------------------------------------- data.json

def write_json(d, st):
    cfg = d["config"]
    papers = []
    for p in d["papers"]:
        rec = {k: p[k] for k in C.PAPER_FIELDS if p.get(k)}
        rec["link"] = C.link(p)
        papers.append(rec)
    out = {
        "meta": {k: cfg.get(k) for k in cfg},
        "stats": st,
        "families": d["families"],
        "mechanisms": d["mechanisms"],
        "attributes": d["attributes"],
        "lines": d["lines"],
        "modalities": d["modalities"],
        "exclusions": d["exclusions"],
        "papers": papers,
        "results": d["results"],
        "survey_table": d["survey_table"],
        "resource_groups": d["resource_groups"],
    }
    C.DOCS.mkdir(exist_ok=True)
    (C.DOCS / "data.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


# --------------------------------------------------------------- README

def md_escape(s):
    return (s or "").replace("|", "\\|").replace("*", "\\*").replace("_", "\\_")


def short_venue(p):
    v = p["venue"] or ""
    y = p["year"] or ""
    return f"{v} {y}".strip()


def item(p):
    name = p["name"] or ""
    link = C.link(p)
    title = md_escape(p["title"])
    head = f"**{md_escape(name)}**, " if name else ""
    tail = f" [[paper]]({link})" if link else ""
    if p.get("code"):
        tail += f" [[code]]({p['code']})"
    new = f" 🆕 Added {p['added'][:7]}." if p.get("added", "survey") != "survey" else ""
    return f"- {head}*{title}*, {md_escape(short_venue(p))}.{tail}{new}"


PARTICLES = {"de", "van", "von", "der", "den", "da", "di", "du", "le", "la", "del"}


def last_name(full):
    t = full.split()
    i = len(t) - 1
    while i > 0 and t[i - 1].lower() in PARTICLES:
        i -= 1
    return " ".join(t[i:])


def first_author(p):
    a = [x for x in C.split(p["authors"]) if x != "et al."]
    more = "et al." in (p["authors"] or "")
    if not a:
        return ""
    if len(a) == 2 and not more:
        return f"{last_name(a[0])} and {last_name(a[1])}"
    return f"{last_name(a[0])} et al." if len(a) > 1 or more else last_name(a[0])


def readme(d, st):
    cfg = d["config"]
    fams = {f["id"]: f for f in d["families"]}
    mechs = {m["id"]: m for m in d["mechanisms"]}
    lines = {x["id"]: x for x in d["lines"]}
    P = d["papers"]
    by_key = {p["citekey"]: p for p in P}
    inc = [p for p in P if p["status"] == "included"]
    methods = [p for p in inc if p["role"] == "method"]
    L = []
    w = L.append

    title = cfg["title"]
    w(f"# {title}")
    w("")
    w(f"Resources for the survey *{title} {cfg.get('subtitle', '')}*.".replace("  ", " "))
    w("")
    links = []
    links.append(f"📄 [Paper]({cfg['paper_url']})" if cfg.get("paper_url") else "📄 Paper (link to be added)")
    links.append(f"🌐 [Website]({cfg['site_url']})")
    links += ["🗂️ [Data](data/)", "📋 [Protocol](PROTOCOL.md)", "📝 [Citation](#-citation)"]
    w(" · ".join(links))
    w("")
    cutoff = cfg.get("literature_cutoff")
    cov = f"The survey covers literature through {cutoff}." if cutoff else "Literature cutoff to be announced."
    w(f"Data version {cfg['version']} ({cfg['data_snapshot']}). {cov} The repository keeps adding work after the cutoff; such records carry their date in the `added` column and are marked below.")
    w("")
    w("## 🧭 Overview")
    w("")
    w("The survey organizes automated data science by **what a task estimates**. Seven problem families are defined by the estimation target θ. "
      "Two methodological lines are compared through a shared formalization of candidate space, search policy, and budget: "
      "classical task-specific automation (five mechanisms, Section 4) and agent-based automation (five mechanisms, Section 5). "
      "The central hypothesis is that the relative value of the two lines depends on objective verifiability and search-space closedness, "
      "with five further task attributes as moderators.")
    w("")
    w(f"This repository holds the coded records behind the survey: **{st['methods']}** method papers, **{st['surveys']}** surveys, "
      f"**{st['resources']}** evaluation resources, and **{st['background']}** background references, together with the result records "
      "discussed in Section 6. The [website]({}) offers the same data with filters.".format(cfg["site_url"]))
    w("")

    # coverage matrix
    w("### Method papers by problem family and mechanism")
    w("")
    cols = [m for m in d["mechanisms"]]
    head = "| Family | " + " | ".join(m["id"] for m in cols) + " | Total |"
    w(head)
    w("|" + "---|" * (len(cols) + 2))
    for f in FAMILY_ORDER:
        row = [sum(1 for p in methods if p["family"] == f and p["mechanism"] == m["id"]) for m in cols]
        total = sum(1 for p in methods if p["family"] == f)
        w(f"| {fams[f]['name']} | " + " | ".join(str(x) if x else "·" for x in row) + f" | {total} |")
    w("")
    w("Columns: " + "; ".join(f"{m['id']} {m['short']}" for m in cols) + ". "
      "Counts use the primary family of each paper. Totals include papers without an assigned mechanism.")
    w("")

    w("## 🧩 Problem families")
    w("")
    w("| Family | Estimation target θ | Evaluation basis | Section |")
    w("|---|---|---|---|")
    for f in FAMILY_ORDER:
        x = fams[f]
        w(f"| [{x['name']}](#{anchor(x['name'])}) | {md_escape(x['theta'][:1].upper() + x['theta'][1:])} | {md_escape(x['evaluation_basis'])} | {x['section']} |")
    w("")
    w("## ⚙️ Mechanisms")
    w("")
    w("| Classical task-specific automation | Agent-based automation |")
    w("|---|---|")
    cl = [m for m in cols if m["line"] == "classical"]
    ag = [m for m in cols if m["line"] == "agent"]
    for a, b in zip(cl, ag):
        w(f"| {a['id']} {a['name']} | {b['id']} {b['name']} |")
    w("")

    w("## 📚 Methods")
    w("")
    w("Papers are listed under their primary problem family, then by line and mechanism. "
      "Excluded candidates and their exclusion codes are kept in [data/papers.csv](data/papers.csv).")
    w("")
    for f in FAMILY_ORDER:
        fp = [p for p in methods if p["family"] == f]
        w(f"### {fams[f]['name']}")
        w("")
        w(f"θ is {fams[f]['theta']}. Selection feedback: {fams[f]['selection_feedback'][:1].lower() + fams[f]['selection_feedback'][1:]}.")
        w("")
        for ln in LINE_ORDER:
            lp = [p for p in fp if p["line"] == ln]
            if not lp:
                continue
            w(f"**{lines[ln]['name']}**")
            w("")
            groups = defaultdict(list)
            for p in lp:
                groups[p["mechanism"]].append(p)
            for mid in sorted(groups, key=lambda x: x or "9"):
                label = f"{mid} {mechs[mid]['name']}" if mid else "Mechanism not assigned"
                w(f"*{label}*")
                w("")
                for p in sorted(groups[mid], key=lambda p: (p["year"], p["name"].lower())):
                    w(item(p))
                w("")
        if not fp:
            w("No method paper in the reviewed corpus has this primary family.")
            w("")

    w("## 🧪 Evaluation resources")
    w("")
    w("Grouped by the decisions they evaluate (Table 6 of the survey).")
    w("")
    grouped = set()
    for g in d["resource_groups"]:
        fam_names = ", ".join(fams[x]["name"] for x in C.split(g["families"]))
        w(f"**{g['label']}**. Decisions evaluated: {g['decisions_evaluated'].lower()}. Scoring: {g['scoring_basis'].lower()}. Families: {fam_names}.")
        w("")
        for k in C.split(g["citekeys"]):
            grouped.add(k)
            w(item(by_key[k]))
        w("")
    rest = [p for p in inc if p["role"] == "resource" and p["citekey"] not in grouped]
    if rest:
        w("**Other evaluation resources**")
        w("")
        for p in sorted(rest, key=lambda p: p["year"]):
            w(item(p))
        w("")

    w("## 📖 Related surveys")
    w("")
    w("| Survey | Organizing axis | Problem families | Method lines | Result-level synthesis |")
    w("|---|---|---|---|---|")
    in_table = set()
    for r in d["survey_table"]:
        keys = C.split(r["citekeys"])
        in_table.update(keys)
        if keys:
            parts = C.split(r["label"])
            label = "; ".join(
                f"[{parts[i]}]({C.link(by_key[k])})" if C.link(by_key[k]) else parts[i]
                for i, k in enumerate(keys))
        else:
            label = f"**{r['label']}**"
        w(f"| {label} | {r['organizing_axis']} | {r['problem_families']} | {r['method_lines']} | {r['result_level_synthesis']} |")
    w("")
    w("Result-level synthesis means that reported performance is compared across methods or systems. "
      "Not used means that problem families are not the organizing axis; it does not mean that the tasks are absent.")
    w("")
    others = [p for p in inc if p["role"] == "survey" and p["citekey"] not in in_table]
    if others:
        w("Other surveys in the corpus:")
        w("")
        for p in sorted(others, key=lambda p: p["year"]):
            w(item(p))
        w("")

    w("## 📊 Reported comparisons")
    w("")
    w("Representative within-family comparisons from Section 6.2 and Table 4. Each row keeps the original setting; "
      "rows are not comparable with each other and are not a leaderboard.")
    w("")
    w("| Family | Comparison | Reported result | Evaluation level |")
    w("|---|---|---|---|")
    for r in d["results"]:
        comp = f"{r['method']} vs. {r['comparator']}" if r["comparator"] else r["method"]
        setting = f"{r['setting']}; budget: {r['budget'][:1].lower() + r['budget'][1:]}" if r["budget"] else r["setting"]
        val = r["method_value"] + (f" vs. {r['comparator_value']}" if r["comparator_value"] else "")
        cost = f"; API cost {r['cost_usd']} USD" if r["cost_usd"] else ""
        res = f"{r['metric']}: {val} ({r['direction']} is better){cost}"
        src = by_key[r["source"]]
        ref = f"{first_author(src)} {src['year']}"
        ref = f"[{ref}]({C.link(src)})" if C.link(src) else ref
        w(f"| {fams[r['family']]['name']} | {md_escape(comp)} ({ref}). {md_escape(setting)} | {md_escape(res)} | {md_escape(r['evaluation_level'])} |")
    w("")

    w("## 🏛️ Background references")
    w("")
    w("Works that define the estimation targets and validation requirements of each family (Section 3).")
    w("")
    for f in FAMILY_ORDER:
        bp = sorted([p for p in inc if p["role"] == "background" and p["family"] == f], key=lambda p: p["year"])
        if not bp:
            continue
        w(f"<details><summary>{fams[f]['name']} ({len(bp)})</summary>")
        w("")
        for p in bp:
            link = C.link(p)
            tail = f" [[paper]]({link})" if link else ""
            w(f"- *{md_escape(p['title'])}*, {md_escape(short_venue(p))}.{tail}")
        w("")
        w("</details>")
        w("")

    w("## 🗂️ Data")
    w("")
    w("| File | Contents |")
    w("|---|---|")
    w("| [data/papers.csv](data/papers.csv) | One row per record: role, inclusion status, metadata, line, mechanism, families, modality, summary, and where the survey cites it |")
    w("| [data/results.csv](data/results.csv) | Result records discussed in Section 6 with setting, budget, cost, and evaluation level |")
    w("| [data/survey_table.csv](data/survey_table.csv) | Table 1, related surveys |")
    w("| [data/resource_groups.csv](data/resource_groups.csv) | Table 6, evaluation resources by decisions evaluated |")
    w("| [data/vocab/](data/vocab/) | Families, mechanisms (with the attribute fit of Table 5), attributes, lines, modalities, exclusion codes |")
    if (C.DATA / "references.bib").exists():
        w("| [data/references.bib](data/references.bib) | BibTeX entries for every record, with DOI, URL, or arXiv identifiers |")
    w("")
    w("Field definitions and coding rules are in [PROTOCOL.md](PROTOCOL.md). To rebuild this README and the website data after editing the tables:")
    w("")
    w("```sh")
    w("python scripts/build.py")
    w("```")
    w("")
    w("Corrections and suggestions are welcome through issues or pull requests. Please edit the CSV files, not the generated outputs.")
    w("")
    w("## 📝 Citation")
    w("")
    authors = " and ".join(cfg.get("authors") or ["AUTHORS"])
    w("```bibtex")
    w("@article{survey-placeholder,")
    w(f"  title   = {{{title} {cfg.get('subtitle', '')}}},".replace("  }", "}"))
    w(f"  author  = {{{authors}}},")
    w("  journal = {arXiv preprint" + (f" arXiv:{cfg['arxiv_id']}" if cfg.get("arxiv_id") else "") + "},")
    w(f"  year    = {{{cfg['data_snapshot'][:4]}}}")
    w("}")
    w("```")
    w("")
    w("## ⚖️ License")
    w("")
    w("Data and documentation: [CC BY 4.0](LICENSE-DATA). Code: [MIT](LICENSE). Paper metadata belongs to the cited works; no full texts are distributed.")
    w("")
    (C.ROOT / "README.md").write_text("\n".join(L), encoding="utf-8")


def anchor(s):
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    d = load()
    errors, warnings = validate(d)
    for x in warnings:
        print("WARN  " + x)
    for x in errors:
        print("ERROR " + x)
    if errors:
        print(f"{len(errors)} errors; nothing written.")
        sys.exit(1)
    st = stats(d)
    print(f"OK: {st['methods']} methods, {st['surveys']} surveys, {st['resources']} resources, {st['background']} background; "
          f"{st['methods_with_link']} methods have a link; {len(warnings)} warnings.")
    if a.check:
        return
    write_json(d, st)
    readme(d, st)
    print("Wrote README.md and docs/data.json.")


if __name__ == "__main__":
    main()
