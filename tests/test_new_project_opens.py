"""After "Create project" the sidebar shows the new project, not the one that was open before."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from busfactor import database as db
from busfactor import orchestrator as orc

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def demo_db(tmp_path, monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "true")
    monkeypatch.setattr(orc, "UPLOADS", tmp_path / "uploads")
    db.set_db_path(tmp_path / "opens.db")
    orc.seed_demo_data()


def test_the_sidebar_follows_a_newly_created_project():
    made = orc.create_project("Greenhouse", "Embedded", [("r.md", b"# Report\n\nWe chose a board.")], ["Lena", "Marco"])
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)
    at.session_state["project"] = orc.DEMO_PROJECT_ID     # the picker still holds the project that was open before
    at.session_state["open-project"] = made.id            # what the setup page sets right after it creates a project
    at.run()
    assert not at.exception, at.exception
    assert at.sidebar.selectbox(key="project").value == made.id
    assert orc.active_project_id() == made.id             # before the fix the picker switched back to the demo
    assert "open-project" not in at.session_state


def test_without_the_hand_over_the_picker_keeps_its_own_choice():
    made = orc.create_project("Greenhouse", "Embedded", [("r.md", b"# Report\n\nWe chose a board.")], ["Lena", "Marco"])
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60)
    at.session_state["project"] = orc.DEMO_PROJECT_ID
    at.run()
    assert at.sidebar.selectbox(key="project").value == orc.DEMO_PROJECT_ID
    assert orc.active_project_id() != made.id
