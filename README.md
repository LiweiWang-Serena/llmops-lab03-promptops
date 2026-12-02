# LLMOps Assignment 1: PromptOps

A small PromptOps application that loads a lightweight Hugging Face causal language model, generates software-issue prompts, and compares three prompt styles.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The default model is `sshleifer/tiny-gpt2`, configured in `src/model.py`. Model files are downloaded by Hugging Face on the first real inference run. Loading is lazy so tests and prompt development do not require a download.

## Run Tests

```bash
make test
```

## Required Workflow

From the repository root, run:

```bash
make install
make lint
make test
make check
```

The expected workflow is:

```bash
make install
make check
```

Run `make check` before submitting. All tests and Ruff linting checks must pass.

Some source and test functions intentionally contain `# TODO: STUDENT IMPLEMENT`.
The related tests are active and should fail until students complete the TODOs.
The model tests use mocked components, so unit tests do not download or execute
the Hugging Face model.

## Run an Analysis

```bash
python -c 'from src.app import analyze_issue; print(analyze_issue("The application returns HTTP 503 errors under heavy traffic.", "v2"))'
```

The same application can be started with:

```bash
make run
```

Run the examples with `v1`, `v2`, and `v3` to compare the generated responses.

## Prompt Evaluation

All three prompts were run with the default model, `sshleifer/tiny-gpt2`, on the issue "The application returns HTTP 503 errors under heavy traffic." using greedy decoding and up to 80 new tokens.

Prompt V1: Observation: The prompt is a single direct instruction. The model echoed the prompt and then repeated the word "factors" for all 80 new tokens.

Prompt V2: Observation: The prompt adds a senior-engineer role and asks for likely causes, checks to run, and a safe fix. The output was identical to V1: the prompt followed by "factors" repeated 80 times.

Prompt V3: Observation: The prompt requires Summary, Likely Causes, Investigation Steps, and Recommended Fix sections. The model again produced only repeated "factors" and none of the requested sections.

With `tiny-gpt2`, none of the prompts produced a useful analysis, and all three outputs were identical after the prompt. This 2.5 MB test model does not follow instructions, so it cannot show differences between prompt styles; it is useful for checking that the pipeline runs end to end. By design, V3 should give the most reviewable responses because it asks for fixed sections, but confirming this requires an instruction-tuned model.
![Prompt versions with tiny-gpt2](prompt_versions_tiny_gpt2.png)
