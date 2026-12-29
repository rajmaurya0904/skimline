import pathlib


def test_changelog_version_entry() -> None:
    changelog_path = pathlib.Path(__file__).parent.parent / "CHANGELOG.md"
    content = changelog_path.read_text(encoding="utf-8")
    assert "0.1.0" in content
