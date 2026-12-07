"""JSON-only stdout launcher; preserve frozen arena/shard source unchanged."""
import contextlib
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
# OpenSpiel may announce unavailable optional integrations on stdout on import.
# Preload its dependencies on stderr, then run the unchanged frozen program.
with contextlib.redirect_stdout(sys.stderr):
    import numpy
    import pyspiel
    from open_spiel.python.algorithms import cfr

target = "arena.py"
if len(sys.argv) > 1 and sys.argv[1] == "shard":
    target = "arena_shards.py"
    del sys.argv[1]
runpy.run_path(str(ROOT / target), run_name="__main__")
