# Representative engineering implementation

The files here are **selected, sanitized or minimally adapted examples** from the private project, not a standalone production framework. The F07 excerpt and tests can run locally; internal production schemas and pinned historical Git fixtures remain private.

## Source samples

- [progress_recovery.py](progress_recovery.py): bounded offline F07 recovery prototype; exact Git revision reads, explicit file/folder collection references, cached immutable reads, basic path/cycle validation. Not a complete resolver.
- [evidence_validator.py](evidence_validator.py) and [candidate-schemas.yaml](candidate-schemas.yaml): public F07-only validation subset used by the published behavioral tests.
- [test_progress_recovery.py](test_progress_recovery.py): focused local tests for inline/file/folder equivalence, lazy versus immediate loading, missing/bad/cyclic/escaping references and existing record compatibility. The original private-record compatibility test is excluded; the published behavioral tests run against generated fixtures.
- [test_delegation_excerpt.py](test_delegation_excerpt.py): a small *independently adapted* demonstration of the scoped-delegation subset checks used in the project. It has no runtime authorization effect.

## Evidence interpretation

Source inspection is not equivalent to test execution. The portfolio contains the F07 schema excerpt and local validator needed to run the published F07 behavioral tests. Other private tests rely on historical pinned Git objects and schemas that are intentionally **not** published here. The project recorded broader suites of 18 passing and 11 passing tests in particular snapshots, with disclosed limitations in [Project evidence](../PROJECT_EVIDENCE.md).

Run the published tests with Python 3 and the declared dependencies. The delegation excerpt is a **new portfolio demonstration**, not an independent reproduction of the original private 11/11 suite:

```bash
python3 -m pip install -r evidence/requirements.txt
python3 -m unittest discover -s evidence -p "test_*.py" -v
```

A real runtime identity/authorization gate requires a separate implementation and assurance review.
