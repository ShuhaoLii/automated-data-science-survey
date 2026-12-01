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
LINE_ORDER = ["algorithmic", "hybrid", "agentic"]
COMPONENT_LINE = {"algorithmic": "4", "hybrid": "4", "agentic": "5"}


def load():
    d = {
        "config": C.load_config(),
        "families": C.read_csv(C.VOCAB / "families.csv"),
        "components": C.read_csv(C.VOCAB / "components.csv"),
        "checks": C.read_csv(C.VOCAB / "checks.csv"),
        "attributes": C.read_csv(C.VOCAB / "attributes.csv"),
        "lines": C.read_csv(C.VOCAB / "lines.csv"),
        "modalities": C.read_csv(C.VOCAB / "modalities.csv"),
        "exclusions": C.read_csv(C.VOCAB / "exclusion_codes.csv"),
        "papers": C.read_csv(C.DATA / "papers.csv"),
        "evidence": C.read_csv(C.DATA / "evidence.csv"),
        "operating_points": C.read_csv(C.DATA / "operating_points.csv"),
        "survey_table": C.read_csv(C.DATA / "survey_table.csv"),
        "resource_groups": C.read_csv(C.DATA / "resource_groups.csv"),
    }
    return d


def validate(d):
    errors, warnings = [], []
    fam = {f["id"] for f in d["families"]}
    comp = {m["id"] for m in d["components"]}
    checks = {c["code"] for c in d["checks"]}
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
        if p["component"] and p["component"] not in comp:
            errors.append(f"{where}: component {p['component']!r}")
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
            if not p["component"]:
                warnings.append(f"{where}: no decision component assigned")
            elif not p["component"].startswith(COMPONENT_LINE.get(p["line"], "?")):
                errors.append(f"{where}: component {p['component']} does not belong to line {p['line']}")
        if role == "background" and not p["family"]:
            errors.append(f"{where}: background record without family")
        if not (p["added"] == "survey" or re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["added"] or "")):
            errors.append(f"{where}: added must be survey or a date YYYY-MM-DD, got {p['added']!r}")
        if len(p["summary"].split()) > 30:
            warnings.append(f"{where}: summary longer than 30 words")

    for i, r in enumerate(d["evidence"], 2):
        where = f"evidence.csv line {i}"
        if r["source"] not in by_key:
            errors.append(f"{where}: unknown source {r['source']}")
        if r["family"] not in fam:
            errors.append(f"{where}: family {r['family']!r}")
        if r["line"] not in lines:
            errors.append(f"{where}: line {r['line']!r}")
        for c in C.split(r["unmet_checks"]):
            if c not in checks:
                errors.append(f"{where}: unknown check {c!r}")
    for r in d["operating_points"]:
        if r["source"] not in by_key:
            errors.append(f"operating_points.csv: unknown source {r['source']}")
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
        matrix[(p["family"], p["component"] or "none")] += 1
    return {
        "methods": len(methods),
        "surveys": sum(p["role"] == "survey" for p in inc),
        "resources": sum(p["role"] == "resource" for p in inc),
        "background": sum(p["role"] == "background" for p in inc),
        "excluded_candidates": sum(p["status"] == "excluded" for p in P),
        "methods_by_line": dict(Counter(p["line"] for p in methods)),
        "methods_by_family": dict(Counter(p["family"] for p in methods)),
        "methods_with_link": sum(bool(C.link(p)) for p in methods),
        "family_by_component": {f"{a}|{b}": n for (a, b), n in sorted(matrix.items())},
        "evidence_rows": len(d["evidence"]),
        "evidence_scenarios": len({r["scenario_id"] for r in d["evidence"]}),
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
        "components": d["components"],
        "checks": d["checks"],
        "attributes": d["attributes"],
        "lines": d["lines"],
        "modalities": d["modalities"],
        "exclusions": d["exclusions"],
        "papers": papers,
        "evidence": d["evidence"],
        "operating_points": d["operating_points"],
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


def full_title(cfg):
    t, sub = cfg["title"].strip(), (cfg.get("subtitle") or "").strip()
    if not sub:
        return t
    return f"{t} {sub}" if t[-1:] in "?!:." else f"{t}: {sub}"


def readme(d, st):
    cfg = d["config"]
    fams = {f["id"]: f for f in d["families"]}
    comps = {m["id"]: m for m in d["components"]}
    lines = {x["id"]: x for x in d["lines"]}
    checks = {c["code"]: c for c in d["checks"]}
    P = d["papers"]
    by_key = {p["citekey"]: p for p in P}
    inc = [p for p in P if p["status"] == "included"]
    methods = [p for p in inc if p["role"] == "method"]
    L = []
    w = L.append

    title = cfg["title"]
    ftitle = full_title(cfg)
    w(f"# {title}")
    w("")
    w(f"Resources for the survey *{ftitle}*.")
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
    w("The survey organizes automated data science by **what a task must produce**. Seven problem families are defined by their analysis target θ, "
      "and seven task attributes describe the setting of each task. Two lines of work are reviewed through the same five decision components "
      "(candidate space, search policy, budget allocation, selection feedback, and experience reuse): **algorithmic automation**, where a procedure "
      "fixed before execution makes the decisions (Section 4), and **agentic automation**, where a large language model makes them at run time (Section 5). "
      "The evidence is read through two task conditions, objective verifiability and search-space closedness; the other five attributes moderate them.")
    w("")
    w(f"This repository holds the coded records behind the survey: **{st['methods']}** method papers, **{st['surveys']}** surveys, "
      f"**{st['resources']}** evaluation resources, and **{st['background']}** background references, together with the evidence table of Section 6. "
      "The survey cites representative systems; the full set of coded records is listed here. "
      "The [website]({}) offers the same data with filters.".format(cfg["site_url"]))
    w("")

    w("### Method papers by problem family and decision component")
    w("")
    alg = [m for m in d["components"] if m["line"] == "algorithmic"]
    ag = [m for m in d["components"] if m["line"] == "agentic"]
    cols = alg + ag
    w("| Family | " + " | ".join(f"{m['id']}" for m in cols) + " | Total |")
    w("|" + "---|" * (len(cols) + 2))
    for f in FAMILY_ORDER:
        row = [sum(1 for p in methods if p["family"] == f and p["component"] == m["id"]) for m in cols]
        total = sum(1 for p in methods if p["family"] == f)
        w(f"| {fams[f]['name']} | " + " | ".join(str(x) if x else "·" for x in row) + f" | {total} |")
    w("")
    w("Columns 4.1 to 4.5 are the components of algorithmic automation and 5.1 to 5.5 those of agentic automation: "
      + "; ".join(f"{a['id']} and {b['id']} {a['name'].lower()}" for a, b in zip(alg, ag)) + ". "
      "Counts use the primary family and the primary decision component of each paper; hybrids are counted with algorithmic automation. "
      "Totals include papers without an assigned component.")
    w("")

    w("## 🧩 Problem families")
    w("")
    w("| Family | Analysis target θ | Example on daily store sales | Evaluation basis | Section |")
    w("|---|---|---|---|---|")
    for f in FAMILY_ORDER:
        x = fams[f]
        w(f"| [{x['name']}](#{anchor(x['name'])}) | {md_escape(x['target'])} | {md_escape(x['example'])} | {md_escape(x['evaluation_basis'])} | {x['section']} |")
    w("")
    w("## ⚙️ Decision components")
    w("")
    w("Both lines are reviewed by the same five decision components. Algorithmic feedback ranks candidates with a score, whereas agentic feedback "
      "also locates what to change; algorithmic automation allocates budget across candidates, whereas most agentic systems treat the budget as a stopping condition.")
    w("")
    w(f"| Component | {lines['algorithmic']['name']} (Section 4) | {lines['agentic']['name']} (Section 5) |")
    w("|---|---|---|")
    for a, b in zip(alg, ag):
        w(f"| **{a['name']}** | {a['id']}. {md_escape(a['description'])} | {b['id']}. {md_escape(b['description'])} |")
    w("")
    w(f"A system is **hybrid** when {lines['hybrid']['description'][2:3].lower()}{lines['hybrid']['description'][3:]}" if False else
      "A system is **hybrid** when a language model only replaces a component of an algorithmic procedure over a fixed candidate space, "
      "as in LLAMBO, which uses one as the surrogate model and candidate sampler of Bayesian optimization (Section 2.2).")
    w("")

    w("## 📚 Methods")
    w("")
    w("Papers are listed under their primary problem family, then by line and decision component. "
      "Excluded candidates and their exclusion codes are kept in [data/papers.csv](data/papers.csv).")
    w("")
    for f in FAMILY_ORDER:
        fp = [p for p in methods if p["family"] == f]
        w(f"### {fams[f]['name']}")
        w("")
        w(f"Analysis target: {fams[f]['target'][:1].lower() + fams[f]['target'][1:]}. Feedback during selection: {fams[f]['selection_feedback'][:1].lower() + fams[f]['selection_feedback'][1:]}.")
        w("")
        for ln in LINE_ORDER:
            lp = [p for p in fp if p["line"] == ln]
            if not lp:
                continue
            w(f"**{lines[ln]['name']}**")
            w("")
            groups = defaultdict(list)
            for p in lp:
                groups[p["component"]].append(p)
            for cid in sorted(groups, key=lambda x: x or "9"):
                label = f"{cid} {comps[cid]['name']}" if cid else "No decision component assigned"
                w(f"*{label}*")
                w("")
                for p in sorted(groups[cid], key=lambda p: (p["year"], p["name"].lower())):
                    w(item(p))
                w("")
        if not fp:
            w("No method paper in the reviewed corpus has this primary family.")
            w("")

    w("## 📊 Evidence by scenario")
    w("")
    w("Representative results from Section 6, arranged by scenario so that a reader can start from a task and see which methods have evidence for it. "
      "Each result is read within the study that reports it; rows are not comparable across studies and do not form a leaderboard.")
    w("")
    w("| Scenario | Method | Line | Shown advantage | Cost | Main caveat | Unmet checks |")
    w("|---|---|---|---|---|---|---|")
    prev = None
    for r in d["evidence"]:
        src = by_key[r["source"]]
        name = f"[{md_escape(r['method'])}]({C.link(src)})" if C.link(src) else md_escape(r["method"])
        if r["scenario_id"] != prev:
            scen = f"**{fams[r['family']]['name']}**: {md_escape(r['scenario'])} ({md_escape(r['feedback_and_space'])})"
        else:
            scen = ""
        prev = r["scenario_id"]
        unmet = " ".join(C.split(r["unmet_checks"])) or "None"
        w(f"| {scen} | {name} | {lines[r['line']]['name'].split()[0]} | {md_escape(r['shown_advantage'])} | {md_escape(r['cost'])} | {md_escape(r['main_caveat'])} | {md_escape(unmet)} |")
    w("")
    w("Unmet checks: " + "; ".join(f"**{c}** {checks[c]['check'][:1].lower() + checks[c]['check'][1:]}" for c in checks) + ". "
      "USD amounts are language-model API costs only.")
    w("")
    if d["operating_points"]:
        src = by_key[d["operating_points"][0]["source"]]
        ref = f"{first_author(src)} {src['year']}"
        ref = f"[{ref}]({C.link(src)})" if C.link(src) else ref
        w(f"Quality and cost can rank systems differently. Operating points from the MARS study ({ref}):")
        w("")
        w("| System | Time limit | Medal rate | Mean API cost (USD) |")
        w("|---|---|---|---|")
        for r in d["operating_points"]:
            w(f"| {r['system']} | {r['time_limit']} | {r['medal_rate']} | {r['api_cost_usd']} |")
        w("")

    w("## 🧪 Evaluation resources")
    w("")
    w("Grouped by the decisions they evaluate.")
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

    w("## 🏛️ Background references")
    w("")
    w("Works that define the analysis targets and validation requirements of each family (Section 3).")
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
    w("| [data/papers.csv](data/papers.csv) | One row per record: role, inclusion status, metadata, line, decision component, families, modality, summary, and where the survey cites it |")
    w("| [data/evidence.csv](data/evidence.csv) | The evidence table of Section 6: scenario, method, line, shown advantage, cost, main caveat, and unmet checks |")
    w("| [data/operating_points.csv](data/operating_points.csv) | Quality and cost operating points discussed in Section 6 |")
    w("| [data/survey_table.csv](data/survey_table.csv) | Related surveys compared in Section 1 |")
    w("| [data/resource_groups.csv](data/resource_groups.csv) | Evaluation resources grouped by the decisions they evaluate |")
    w("| [data/vocab/](data/vocab/) | Families, decision components, task attributes, lines, evidence checks, modalities, exclusion codes |")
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
    w(f"  title   = {{{ftitle}}},")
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
