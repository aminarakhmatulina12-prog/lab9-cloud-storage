from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_storage_project_files_exist():
    assert (ROOT / "app" / "storage_demo.py").exists()
    assert (ROOT / "requirements.txt").exists()


def test_environment_is_protected():
    gitignore = (ROOT / ".gitignore").read_text()
    example = (ROOT / ".env.example").read_text()

    assert ".env" in gitignore
    assert "STORAGE_ENDPOINT=" in example
    assert "STORAGE_SECRET_KEY=" in example
