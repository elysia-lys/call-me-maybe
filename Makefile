PYTHON = .venv/bin/python
PIP = .venv/bin/pip
MAIN = 

VENV = .venv/.installed

.PHONY: install run debug clean lint lint-strict

install: $(VENV)

$(VENV): requirements.txt
	$(PIP) install -r requirements.txt

run: $(VENV)
	$(PYTHON) $(MAIN)

debug: $(VENV)
	$(PYTHON) -m pdb $(MAIN)

clean: rm -rf .venv

lint: $(VENV)
	.venv/bin/flake8 .
	.venv/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: $(VENV)
	.venv/bin/flake8 .
	.venv/bin/mypy . --strict

