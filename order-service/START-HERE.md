# Run the cancellation exercise

This directory is the coding agent's workspace. Use a new extracted copy for each
attempt. Do not reset or overwrite a previous run. No API key or server is needed.

1. Ask your agent to read AGENTS.md and README.md. Run the baseline:
   `python3 -m unittest discover -s tests -v` (3 tests should pass).
2. Paste planning prompt 1 from Prompts.md. It should inspect the code and identify
   which cancellation rules are not established by the code.
3. Supply the prepared decisions from Business-Rules.md. These are fictional
   workshop requirements. Ask the agent to save agreed criteria in docs/spec.md.
4. Paste implementation prompt 2. Let it implement the task and add behavior tests.
5. Inspect changed files and test output. Check success, repeat, invalid state,
   missing order, notification recipient and unchanged existing behavior.
6. Ask it to save decisions and verification evidence in docs/handoff.md.

The notifier records messages in memory and sends no real email. Python 3.10+;
standard library only. If Python is absent, use a partner's setup. The exercise
works without Git; a local Git history is optional for inspecting the diff.

If the agent sees Business-Rules.md during inspection, use its proposed spec as
the planning result instead of forcing unnecessary questions.

The same prompts are available individually in prompts/*.txt. On Windows, use
`py -3` instead of `python3` if needed.
