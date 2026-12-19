"""Build editable instructor copies with the standard library, including before SDK setup."""
from pathlib import Path

from scripts.package_starters import content

R21 = Path(__file__).parent / "r21"
DATA = "data/research_data.csv"


def checkpoints():
    """Use the course generator for CP0–CP4 and keep the CP2 experiment separate."""
    for stage in range(5):
        yield f"CP{stage}", content("research", stage)

    # Keep the normal CP2 client utilities. Only the teaching variant uses these
    # six replacements, including a fixed independent expectation for ID 1.
    variant = content("research", 2)
    for name in (DATA, "functions.py", "schemas.py", "server.py", "expected.json", "probe.py"):
        variant[name] = (R21 / name).read_bytes()
    variant["README.md"] = (
        b"# Research CP2-R2.1\n\nID 1 starts at 73. In VS Code choose D3 3 Lab > R21 / Test. "
        b"Change 73 to 68, save and repeat to see a records mismatch. Restore 73 and retest.\n"
    )
    yield "R21", variant
