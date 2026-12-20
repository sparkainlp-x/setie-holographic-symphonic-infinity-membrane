# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from water_common import run_scored
if __name__ == "__main__":
    run_scored("v0.2.0", list(range(8500000, 8500096)),
               list(range(8600000, 8600096)), "v020")
