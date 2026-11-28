# LOTL tutorial: Reading Planner

Reading Planner is a deliberately small application for learning LOTL on a real
codebase. It loads a book catalogue, remembers a reader's preferences, ranks the
available books, writes a plan, and invokes a small telemetry hook.

It uses only the Python standard library. Run it with Python 3.11 or newer:

```sh
python -m reading_planner
python -m unittest discover -s tests -v
```

The first command writes `.reading-planner-preferences.json` and
`reading-plan.json` in the current directory. Both files are ignored by Git;
delete the preferences file to choose again.

## Architecture

```text
reading_planner/
  domain/       data shapes and pure ranking logic
  application/  the create-reading-plan use case
  adapters/     catalogue, storage, and console boundaries
  support/      telemetry that supports the use case
```

The project gives a LOTL walkthrough a compact set of honest examples:

- `domain/models.py` contains Forms and named Values.
- `domain/planning.py` contains Transformations, computation, and control flow.
- `adapters/` contains filesystem and console boundaries.
- `support/telemetry.py` isolates the exact call that the LOTL catalogue can tag
  as Support.
- `application/create_plan.py` crosses those boundaries in one readable use case.
- `__main__.py` has a small `run` coordinator that calls the use case and output
  adapter without producing a value.

The LOTL project catalogue and bundled walkthrough are intentionally maintained
by the LOTL composition repository, rather than coupling this example to a
particular LOTL release.
