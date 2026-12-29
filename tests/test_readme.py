import pathlib


def test_readme_opening_paragraph():
    readme_path = pathlib.Path(__file__).parent.parent / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    lines = [line.rstrip("\n") for line in content.splitlines()]
    # Find first non-empty line after the title line
    # Skip title line(s) starting with '#'
    i = 0
    while i < len(lines) and lines[i].startswith("#"):
        i += 1
    # Skip blank lines
    while i < len(lines) and lines[i].strip() == "":
        i += 1
    assert i < len(lines), "README is empty after title"
    opening = lines[i]
    expected = "**Skimline turns long PDFs into concise markdown summaries.**"
    assert opening == expected, f"Expected opening paragraph to be {expected!r}, got {opening!r}"


def test_readme_worked_example_presence():
    readme_path = pathlib.Path(__file__).parent.parent / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    assert "skimline paper.pdf -o summary.md" in content


def test_readme_how_it_works_heading():
    readme_path = pathlib.Path(__file__).parent.parent / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    lines = [line.rstrip("\n") for line in content.splitlines()]
    assert "## How it works" in lines


def test_readme_limitations_contains_current_constraints():
    readme_path = pathlib.Path(__file__).parent.parent / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    assert "current constraints" in content.lower()

