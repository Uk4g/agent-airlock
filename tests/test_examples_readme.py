"""examples/README.md lists every example and its links resolve."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
README = (EXAMPLES / "README.md").read_text(encoding="utf-8")


def test_every_example_is_listed() -> None:
    missing = [
        path.name
        for path in sorted(EXAMPLES.iterdir())
        if (path.suffix == ".py" or path.is_dir()) and path.name not in README
    ]
    assert not missing, f"examples/README.md does not list: {missing}"


def test_relative_links_resolve() -> None:
    targets = re.findall(r"\]\(([^)]+)\)", README)
    broken = []
    for target in targets:
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#", 1)[0]
        if path and not (EXAMPLES / path).exists():
            broken.append(target)
    assert not broken, f"examples/README.md dead links: {broken}"


def test_repository_links_use_the_right_owner() -> None:
    owners = re.findall(r"github\.com/([^/\s)]+)/agent-airlock", README)
    assert owners
    assert set(owners) == {"sattyamjjain"}
