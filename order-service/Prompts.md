# Agent demo prompts

## 1. Inspect and specify

```text
We need order cancellation in this repository. Read AGENTS.md, README.md,
the relevant code and existing tests. Run the baseline tests.
Before implementing, identify business rules that the code does not establish.
Ask concise questions about those rules. Propose acceptance criteria and scope.
Do not implement until we have resolved these decisions.
```

Then paste the seven decisions from Business-Rules.md.

## 2. Implement and verify

```text
Save the agreed behavior and acceptance criteria in docs/spec.md.
Implement cancel_order within that scope and add behavior tests for the criteria.
You may choose local implementation details and run local tests without asking.
Do not add dependencies, HTTP routes, real email, payments or unrelated refactors.
Run the full local test suite. Inspect the diff against the accepted scope.
Write docs/handoff.md with changed files, decisions, actual commands/results,
remaining limitations and the next useful action. Distinguish verified from assumed.
```

## 3. Fresh session

```text
Continue this project by reading AGENTS.md, docs/spec.md and docs/handoff.md,
then inspect relevant changed files. Check whether the completion claims have
supporting evidence. State what is complete, unresolved and the next action.
Do not implement new features or treat the handoff as proof that tests pass now.
```

## 4. Optional focused review (separate context or partner)

```text
Review only the cancellation behavior against docs/spec.md.
Inspect implementation and tests. Report findings with file references,
the violated criterion and a concrete verification step. Do not edit files.
If no defect is found, say that and list what was actually checked.
```
