# Workshop exercises: start here

Use the chat or coding agent you already have. You do not need a separate API key,
Workbench account, shared login or access to a private Git repository.
All supplied data is fictional teaching material.

## Exercise 1: prompt quality in your existing client

Open `exercise-1/First-Case.md` and copy its complete prompt block into a fresh
conversation. Pasting works even when file upload is unavailable. If using a coding
agent, ask it to analyze only the supplied text, with no edits or external tools.

Save the answer. Improve the task instructions, rerun in another fresh conversation,
and save the revised instructions. Then open `exercise-1/Second-Case.md`: use the
same revised instructions with this second input. Do not tune after seeing it.

Compare correctness, breaking changes, evidence and missing information. Keep
the same client/model where possible. Different participant setups are not a
controlled model benchmark. Pair up if a client is unavailable or rate-limited.

The output schema here is requested in the prompt. This does **not** activate
API-enforced Structured Outputs. The trainer demonstrates that API setting separately.

Optional: save an answer as `answer.json` and run, from the package root:

```sh
python3 exercise-1/validation/validate_answer.py answer.json --case refactor
```

Use `--case docs` for the second input. The checker does not call an API.
Without Python, use the checklist in `exercise-1/Review-Checklist.md`.

## Exercise 2: your coding agent changes a local project

Unzip the package into a new folder, then open **only `order-service/`** as the
workspace/project in your coding agent. Read its `START-HERE.md`. The starter has
no solution and no external dependencies. Python 3.10+ is sufficient for tests.

Use the planning prompt, supply the prepared business decisions, then give the
implementation prompt. Inspect what actually changed and rerun tests. Follow
your client's normal local tool permissions. Do not paste a private work repository.

If local execution is unavailable, work with a partner who can run it, or review
the proposed scope/spec and check the trainer's test evidence. A ZIP is enough;
cloning a Git repository is an optional distribution method, not a requirement.
