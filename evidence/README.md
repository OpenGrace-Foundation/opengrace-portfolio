# Representative engineering implementation

The files here are **selected, sanitized or minimally adapted examples** from the private project, not a standalone production framework. Internal imports, schemas and pinned historical Git test fixtures remain in the private project.

## Source samples

- [progress_recovery.py](progress_recovery.py): bounded offline F07 recovery prototype; exact Git revision reads, explicit file/folder collection references, cached immutable reads, basic path/cycle validation. Not a complete resolver.
- [test_progress_recovery.py](test_progress_recovery.py): focused local tests for inline/file/folder equivalence, lazy versus immediate loading, missing/bad/cyclic/escaping references and existing record compatibility. The last test depends on private fixtures and is not standalone.
- [test_delegation_excerpt.py](test_delegation_excerpt.py): a small *independently adapted* demonstration of the scoped-delegation subset checks used in the project. It has no runtime authorization effect.

## Evidence interpretation

Source inspection is not equivalent to test execution. Private tests originally ran with candidate schema bundles, historical pinned Git objects and a validator module that are intentionally **not** published here. The project recorded broader suites of 18 passing and 11 passing tests in particular snapshots, with disclosed limitations in [Project evidence](../PROJECT_EVIDENCE.md).

The self-contained delegation excerpt below can be run directly with Python 3 standard library; it is a **new portfolio demonstration**, not an independent reproduction of the original private 11/11 suite:

```bash
python3 evidence/test_delegation_excerpt.py
```

A real runtime identity/authorization gate requires a separate implementation and assurance review.
