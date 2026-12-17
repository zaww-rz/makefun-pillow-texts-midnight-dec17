import ast
import subprocess
import sys
import tempfile
from pathlib import Path

EXPECTED = "Stolen at 11:30, stolen back at 12:04, and my pillowcase came off in the transfer. I am not a custody arrangement."


def entry_from_source() -> str:
    tree = ast.parse(Path(__file__).with_name("main.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "ENTRY" for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError("ENTRY not found in main.py")


def test_entry() -> None:
    entry = entry_from_source()
    assert entry == EXPECTED, entry
    assert 1 <= len(entry) <= 140, len(entry)
    assert entry.endswith("."), entry
    assert "\n" not in entry and "\r" not in entry, entry
    assert entry.strip() == entry and entry.strip(), entry


def test_main_runs() -> None:
    main = Path(__file__).with_name("main.py")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(main)], cwd=tmp, check=True)


if __name__ == "__main__":
    test_entry()
    test_main_runs()
    print(f"OK: {len(EXPECTED)} chars, ends with period, one line")
