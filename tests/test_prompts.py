import pytest

from src.prompts import prompt_v1, prompt_v2, prompt_v3

ISSUE = "The API returns HTTP 503 errors under heavy traffic."
SECTIONS = ("Summary", "Likely Causes", "Investigation Steps", "Recommended Fix")


def test_each_prompt_is_a_string_and_contains_issue():
    prompts = [prompt_v1(ISSUE), prompt_v2(ISSUE), prompt_v3(ISSUE)]

    assert all(isinstance(prompt, str) for prompt in prompts)
    assert all(ISSUE in prompt for prompt in prompts)


def test_prompt_versions_are_distinct():
    assert len({prompt_v1(ISSUE), prompt_v2(ISSUE), prompt_v3(ISSUE)}) == 3


def test_prompt_rejects_blank_issue():
    for prompt_builder in (prompt_v1, prompt_v2, prompt_v3):
        with pytest.raises(ValueError, match="non-empty"):
            prompt_builder("   ")


def test_prompts_strip_surrounding_whitespace():
    for prompt_builder in (prompt_v1, prompt_v2, prompt_v3):
        assert prompt_builder(f"  {ISSUE}  ") == prompt_builder(ISSUE)


def test_prompt_v2_adds_engineering_role():
    assert "senior software engineer" in prompt_v2(ISSUE)


def test_prompt_v3_requests_all_sections():
    prompt = prompt_v3(ISSUE)

    for section in SECTIONS:
        assert section in prompt
