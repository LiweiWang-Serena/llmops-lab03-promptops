import pytest

from src import app

ISSUE = "The service returns HTTP 503 errors."


def test_analyze_issue_selects_prompt_and_returns_model_response(monkeypatch):
    seen = {}

    def fake_generate(prompt):
        seen["prompt"] = prompt
        return "diagnosis"

    monkeypatch.setattr(app, "generate_text", fake_generate)

    assert app.analyze_issue(ISSUE, "v2") == "diagnosis"
    assert ISSUE in seen["prompt"]


def test_analyze_issue_rejects_unknown_prompt_version():
    with pytest.raises(ValueError, match="unknown prompt version"):
        app.analyze_issue(ISSUE, "v9")


@pytest.mark.parametrize("version", ["v1", "v2", "v3"])
def test_analyze_issue_uses_matching_prompt_builder(monkeypatch, version):
    monkeypatch.setattr(app, "generate_text", lambda prompt: prompt)

    assert app.analyze_issue(ISSUE, version) == app.PROMPT_BUILDERS[version](ISSUE)


def test_analyze_issue_accepts_version_with_spaces_and_capitals(monkeypatch):
    monkeypatch.setattr(app, "generate_text", lambda prompt: prompt)

    assert app.analyze_issue(ISSUE, " V3 ") == app.prompt_v3(ISSUE)


def test_analyze_issue_validates_before_calling_model(monkeypatch):
    def fail_generate(prompt):
        raise AssertionError("the model must not be called")

    monkeypatch.setattr(app, "generate_text", fail_generate)

    with pytest.raises(ValueError, match="unknown prompt version"):
        app.analyze_issue(ISSUE, "v9")
    with pytest.raises(ValueError, match="non-empty"):
        app.analyze_issue("   ", "v1")
