TEX ?= ../paper/main.tex
BIB ?= ../paper/ref.bib

.PHONY: build check paper links serve

build:          ## validate data and regenerate README.md and docs/data.json
	python3 scripts/build.py

check:          ## validate data only
	python3 scripts/build.py --check

paper:          ## compare records with the manuscript and refresh citation columns
	python3 scripts/check_tex.py $(TEX) --write
	python3 scripts/build.py

links:          ## fill identifiers from the private bib and export data/references.bib
	python3 scripts/add_links.py --bib $(BIB)
	python3 scripts/build.py

serve:          ## preview the website at http://localhost:8000
	cd docs && python3 -m http.server 8000
