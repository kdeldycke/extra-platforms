# {octicon}`git-pull-request` Contribution guide

Two more sets of rules come from [repomatic](https://repomatic.net), which manages this repository: its [dependency policy](https://repomatic.net/dependencies) for version specifiers and floor comments, and its [commit-message rules](https://repomatic.net/commit-messages).

To add a new Linux distribution, you can get inspiration from these pull requests:

- [#156](https://github.com/kdeldycke/extra-platforms/pull/156)
- [#94](https://github.com/kdeldycke/extra-platforms/pull/94)

## Development commands

### Run the tests

```shell-session
# Run all tests.
$ uv run --frozen --group test -- pytest

# Run all tests with coverage, the way the tests workflow does.
$ uv run --frozen --group test -- coverage run --module pytest --numprocesses=logical --dist=loadgroup
$ uv run --frozen --group test -- coverage combine
$ uv run --frozen --group test -- coverage report --show-missing

# Run a single test file.
$ uv run --frozen --group test -- pytest tests/test_platform_data.py

# Run a specific test.
$ uv run --frozen --group test -- pytest tests/test_platform_data.py::test_function_name

# Run tests in parallel.
$ uv run --frozen --group test -- pytest --numprocesses=auto
```

### Check the types

```shell-session
$ uv sync --frozen --all-extras --all-groups
$ uvx --exclude-newer '1 week' repomatic run ty
```

Pass no file list. The tool runner resolves ty's targets from the repository's Python file inventory, which covers `extra_platforms`, `tests` and `docs`. The Lint workflow also runs `repomatic run ty` with no file list, so naming a single package here would type-check less than CI does. ty reads the types of each dependency from the project virtualenv, so sync every group first, as the Lint workflow does: a missing group turns its imports into `import-not-found` errors. CI pins `repomatic` to the release that its `uses:` refs name.

### Build the documentation

Build the documentation on Python 3.12 or newer, the floor the `docs` group sets:

```shell-session
$ uv run --frozen --group docs -- sphinx-build -b html --fail-on-warning ./docs ./docs/_build
```

`--fail-on-warning` matches CI, where `[tool.repomatic] sphinx.fail-on-warning` fails the build on any warning.

## `AGENTS.md` file

```{include} ../AGENTS.md
:start-line: 2
```
