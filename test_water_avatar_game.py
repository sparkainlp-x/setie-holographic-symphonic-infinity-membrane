# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Headless tests for the single-file SETIE water avatar game."""
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
HTML = (ROOT / "water-avatar-game.html").read_text(encoding="utf-8")


def _run_node(tmp_path):
    node = shutil.which("node")
    assert node, "node required for game dynamics test"
    js = re.search(r"<script>(.*)</script>", HTML, re.S).group(1)
    game_js = tmp_path / "game.js"
    game_js.write_text(js, encoding="utf-8")
    script = f"""
const {{makeGame}} = require({json.dumps(str(game_js))});
function run(o){{const g=makeGame(o);let s;for(let i=0;i<60;i++)s=g.step();return s}}
const g=makeGame(); const before=g.state(); g.observe(); const after=g.state();
console.log(JSON.stringify({{
  graded: run({{}}), sharp: run({{refraction:"sharp"}}),
  none: run({{portalMode:"none"}}), knowingOff: run({{knowing:false}}),
  observeCrystDelta: after.cryst-before.cryst,
  observeStepDelta: after.t-before.t
}}));
"""
    out = subprocess.run([node, "-e", script], capture_output=True,
                         text=True, timeout=60, check=True)
    return json.loads(out.stdout)


def test_game_en_fr_honest_limits():
    for token in ["Water Avatar Game", "Jeu SETIE Avatar Eau",
                  "classical toy", "no claim about water",
                  "graded", "sharp", "turbulence", "Observe"]:
        assert token.lower() in HTML.lower()


def test_game_dynamics_graded_beats_sharp_and_portals_necessary(tmp_path):
    r = _run_node(tmp_path)
    assert r["graded"]["cryst"] >= 0.70 and r["graded"]["won"]
    assert r["graded"]["cryst"] > r["sharp"]["cryst"]
    assert r["none"]["cryst"] < 0.10
    assert r["knowingOff"]["cryst"] < 0.10


def test_game_observe_changes_no_state(tmp_path):
    r = _run_node(tmp_path)
    assert r["observeCrystDelta"] == 0.0
    assert r["observeStepDelta"] == 0
