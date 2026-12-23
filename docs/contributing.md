# {octicon}`git-pull-request` Contribution guide

This page holds the commands and the rules for developing Extra Platforms. The rules are rendered from its [`AGENTS.md`](https://github.com/kdeldycke/extra-platforms/blob/main/AGENTS.md), at the end of this page. Two more sets of rules come from [repomatic](https://repomatic.net), which manages this repository: its [dependency policy](https://repomatic.net/dependencies) for version specifiers and floor comments, and its [commit-message rules](https://repomatic.net/commit-messages).

## Add a platform

A new platform touches the same files each time. Commit [`dd5f8c5`](https://github.com/kdeldycke/extra-platforms/commit/dd5f8c58d976a7135f92fd9e77b3f88d73f8b673), which added AOSC OS, is the model. Keep each entry in the alphabetical order of the platform's ID:

- `extra_platforms/platform_data.py`: the `Platform` instance.
- `extra_platforms/detection.py`: the `is_<id>()` detection function.
- `extra_platforms/group_data.py`: the platform in `ALL_PLATFORMS` and in its family group, like `LINUX` or `BSD`.
- `extra_platforms/__init__.py`: the import and the `__all__` entry of the platform and of its detection function.
- `extra_platforms/pytest.py`: the type annotations of the `skip_<id>` and `unless_<id>` decorators.
- `tests/test_detection.py`: a test that fakes the host and checks what `current_platform()` returns.
- `readme.md`: the `pycon` examples that list the platforms.
- `pyproject.toml`: a keyword.
- `changelog.md`: one entry.

A platform of the `BSD` group also touches the lists of the members of `BSD`: the `pycon` examples of `docs/groups.md`, and the expected sets of `tests/test_group.py`.

The tables and diagrams of `docs/` and the mindmaps of the readme are generated blocks: never edit them by hand. Regenerate them with:

```shell-session
$ uv run --frozen --group docs -- click-extra refresh-directives docs/ readme.md
```

The `update-docs` job of the autofix workflow runs the same refresh in CI. The test suite fails when a `pycon` example or a readme mindmap misses the new platform.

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
$ uv run --frozen --with repomatic -- repomatic run ty
```

Pass no file list. The tool runner resolves ty's targets from the repository's Python file inventory, which covers `extra_platforms`, `tests` and `docs`. The Lint workflow also runs `repomatic run ty` with no file list, so naming a single package here would type-check less than CI does. ty reads the types of each dependency from the project virtualenv, so sync every group first, as the Lint workflow does: a missing group turns its imports into `import-not-found` errors. `uv run` resolves `repomatic` within the cooldown window of `[tool.uv] exclude-newer`, which `uvx` ignores. CI pins `repomatic` to the release that its `uses:` refs name.

### Build the documentation

Build the documentation on Python 3.12 or newer, the floor the `docs` group sets:

```shell-session
$ uv run --frozen --group docs -- sphinx-build -b html --fail-on-warning ./docs "$(mktemp -d)"
```

Build into a new directory each time, as above: the dead-link check of click-extra reads every HTML file of the output directory, so a page left from an earlier build fails `--fail-on-warning`. Sphinx names the directory on its last line. `--fail-on-warning` matches CI, where `[tool.repomatic] sphinx.fail-on-warning` fails the build on any warning.

```{todo}
Replace the `prune_build_artifacts()` hook of `docs/conf.py` with the one that click-extra [`10.6.0`](https://github.com/kdeldycke/click-extra/releases/tag/v10.6.0) ships, once `uv.lock` holds that release. Delete `prune_build_artifacts()` and `setup()`, set `click_extra_prune_build_artifacts = True`, and delete the imports that only they use. Then raise the `click-extra[sphinx]` floor of the `docs` group to `>=10.6`.
```

## `AGENTS.md` file

```{include} ../AGENTS.md
:start-line: 2
```
