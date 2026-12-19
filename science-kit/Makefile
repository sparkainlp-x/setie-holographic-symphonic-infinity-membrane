# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
PYTHON ?= python3

.PHONY: test reproduce reproduce-quick install
test:
	PYTHONPATH=src $(PYTHON) -m pytest tests -q

reproduce:
	PYTHONPATH=src $(PYTHON) reproduce_v08.py

reproduce-quick:
	PYTHONPATH=src $(PYTHON) reproduce_v08.py --quick

install:
	$(PYTHON) -m pip install -e ".[dev]"
