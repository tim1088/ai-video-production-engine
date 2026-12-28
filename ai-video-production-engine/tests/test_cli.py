import json
from pathlib import Path
from video_engine.cli import validate_project

def test_valid_project(tmp_path: Path):
    project = {
        "title": "Test",
        "format": "short",
        "scenes": [{"id": "scene-1"}]
    }
    path = tmp_path / "project.json"
    path.write_text(json.dumps(project), encoding="utf-8")
    assert validate_project(path) == 0

def test_missing_scenes(tmp_path: Path):
    path = tmp_path / "project.json"
    path.write_text(json.dumps({"title": "Test", "format": "short"}), encoding="utf-8")
    assert validate_project(path) == 1
