"""Launch application, never execute update archives."""
import os
import pathlib
import runpy
import sys

ROOT = pathlib.Path(__file__).resolve().parent
if len(sys.argv) > 1:
    raise SystemExit('Unsupported candidate launch argument')
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
runpy.run_path(str(ROOT / 'studio.py'), run_name='__main__')
