"""Gold dataset v3.0 is frozen (record 0027): any edit of the three files fails here, and the scripts that write them refuse."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

GOLD = Path(__file__).parents[1] / "eval" / "gold"
V3 = GOLD / "v3"
# the hashes of v3.0-rc.1 as record 0027 states them; the freeze did not change the files
FROZEN = {"dev.jsonl": "959874c9490326dff1b029a0c8e8ce74540551063df32ad47e3d38be1cc30c2f",
          "validation.jsonl": "cfea78704df66e8eb34c84b169ce4bee0f30035e971df9bc8f81228987f26b32",
          "final.jsonl": "bde4a09d19839a7c09c9001d65dec83b01d191181f1c1e459a5ce7504de304dc"}


def script(name: str):
    spec = importlib.util.spec_from_file_location(name, GOLD / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_manifest_says_frozen_and_names_the_hashes_of_record_0027():
    manifest = json.loads((V3 / "MANIFEST.json").read_text())
    assert (manifest["dataset"], manifest["status"]) == ("v3.0", "frozen")
    assert {name: f["sha256"] for name, f in manifest["files"].items()} == FROZEN


@pytest.mark.parametrize("name", sorted(FROZEN))
def test_the_file_has_not_changed_since_the_freeze(name):
    # the hash only: the file is read as bytes and nothing of it is printed
    assert hashlib.sha256((V3 / name).read_bytes()).hexdigest() == FROZEN[name]


@pytest.fixture
def frozen_dir(tmp_path):
    (tmp_path / "MANIFEST.json").write_text(json.dumps({"dataset": "v3.0", "status": "frozen", "files": {}}))
    return tmp_path


def test_migrate_apply_refuses(frozen_dir):
    with pytest.raises(SystemExit, match="frozen"):
        script("migrate").apply({}, frozen_dir, frozen_dir)


def test_new_questions_apply_refuses(frozen_dir):
    with pytest.raises(SystemExit, match="frozen"):
        script("new_questions").apply([], frozen_dir, frozen_dir)


def test_second_annotation_apply_refuses(frozen_dir, monkeypatch):
    s = script("second_annotation")
    monkeypatch.setattr(s, "V3", frozen_dir)
    with pytest.raises(SystemExit, match="frozen"):
        s.apply({}, frozen_dir, frozen_dir)
