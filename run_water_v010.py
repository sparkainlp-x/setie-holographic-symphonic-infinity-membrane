# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from water_common import run_scored
if __name__ == "__main__":
    run_scored("v0.1.0", list(range(8300000, 8300096)),
               list(range(8400000, 8400096)), "v010")
