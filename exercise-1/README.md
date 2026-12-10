# Exercise 1: prompt quality

12 minutes work + 8 minutes debrief. No API key required.

1. Use First-Case.md in a fresh conversation. Save the answer.
2. Improve the instructions; preserve the schema and input. Rerun fresh.
3. Reuse those instructions with Second-Case.md in another fresh conversation.
4. Compare using Review-Checklist.md and record your findings in Results.md.

The .txt files contain the same prompt content without Markdown fences. For
Second-Case.txt, prepend your revised task instructions. Alternatively, combine
baseline-prompt.txt, schema.json and inputs/refactor.diff yourself, keeping input
data distinct from instructions. inputs/docs.diff is the held-out case.

Both diffs are synthetic analysis samples. Do not apply them to the exercise-2
starter and do not expect their referenced project or tests to run here.
Exercise 2 is a separate simplified OrderService implementation.

From the exercises folder, optionally run:

```sh
python3 exercise-1/validation/validate_answer.py answer.json --case refactor
```

Use --case docs for the second input. On Windows, use py -3 instead of python3
if needed. Save raw JSON or one complete JSON code block in answer.json.
The checker is offline-only. It checks this schema subset and whether quotes
occur in the original diff, not the truth of the interpretation.
