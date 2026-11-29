import importlib.metadata as metadata
import json
import os
import subprocess
import sys
from pathlib import Path

from csv2md import __version__, csv_to_markdown

dist = metadata.distribution("csv2md")
assert dist.version == "1.0.1" == __version__
assert dist.metadata["Requires-Python"] == ">=3.9"
assert dist.metadata.get_all("Requires-Dist") is None
files = {str(item) for item in dist.files or []}
top_levels = {
    name.split("/", 1)[0] for name in files
    if not name.endswith("/")
    and not name.split("/", 1)[0].endswith(".dist-info")
    and not name.startswith("../")
}
assert top_levels == {"csv2md"}, top_levels
entry_name = next(name for name in files if name.endswith("entry_points.txt"))
entry_points = dist.locate_file(entry_name).read_text(encoding="utf-8")
assert "csv2md = csv2md.cli:main" in entry_points

executable_name = "csv2md.exe" if os.name == "nt" else "csv2md"
root = Path(sys.executable).parent
candidates = [root / executable_name, root / "Scripts" / executable_name]
executable = next((path for path in candidates if path.is_file()), None)
assert executable is not None, candidates

env = os.environ.copy()
env["PYTHONIOENCODING"] = "cp1252:strict"
env["PYTHONUTF8"] = "0"
env["PYTHONPATH"] = ""


def run(*args, stdin=None, expected=0):
    result = subprocess.run(
        args, input=stdin, env=env, capture_output=True,
        text=True, encoding="utf-8",
    )
    assert result.returncode == expected, result.stderr
    return result


assert run(sys.executable, "-m", "csv2md", "--version").stdout.strip() == "csv2md 1.0.1"
assert run(str(executable), "--version").stdout.strip() == "csv2md 1.0.1"
assert "零依赖" in run(sys.executable, "-m", "csv2md", "--help").stdout

result = run(str(executable), stdin="名称,数量\n键盘,3\n")
assert "| 名称 | 数量 |" in result.stdout
assert "| 键盘 | 3 |" in result.stdout

result = run(str(executable), "--json", stdin="a,b\n1,2")
data = json.loads(result.stdout)
assert data["source"] == "(标准输入)"
assert data["markdown"] == "| a | b |\n| --- | --- |\n| 1 | 2 |"

assert csv_to_markdown('\ufeffa,b\n"x\ny",z') == (
    "| a | b |\n| --- | --- |\n| x<br>y | z |"
)
assert csv_to_markdown("a,b\nx\\|y,2").splitlines()[2] == r"| x\\\|y | 2 |"

print("csv2md installed smoke: OK")
