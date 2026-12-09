import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

for script in ["acquire_data.py", "data_cleaning.py", "quality_check.py", "analysis.py"]:
    print(f"Running {script}")
    subprocess.run([sys.executable, script], cwd=ROOT, check=True)
