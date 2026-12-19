# AGENTS.md

This file provides guidance to [Claude Code](https://claude.ai/code) when working with code in this repository.

It carries only what is specific to Extra Platforms. The generic conventions (code style, typing, commit messages, changelog length, file naming, documentation and testing rules) come from the maintainer's machine-wide instructions file and from the conventions of [`kdeldycke/repomatic`](https://github.com/kdeldycke/repomatic), whose reusable workflows this repository consumes. A few rules below deliberately depart from those generic ones. Each says so, and names the reason.

## Project overview

Extra Platforms is a Python library for detecting and managing platform/OS information.

It provides:

- Detection of architectures, platforms (operating systems), shells, terminals, CI systems, and agents
- Grouping of platforms into families (like `LINUX`, `BSD`, `UNIX`)
- Pytest decorators for conditional test skipping (`@skip_<id>`, `@unless_<id>`)

## Commands

### Testing

```shell-session
# Run all tests.
$ uv run --group test pytest

# Run all tests with coverage, the way the tests workflow does.
$ uv run --group test coverage run --module pytest --numprocesses=logical --dist=loadgroup
$ uv run --group test coverage combine
$ uv run --group test coverage report --show-missing

# Run a single test file.
$ uv run --group test pytest tests/test_platform_data.py

# Run a specific test.
$ uv run --group test pytest tests/test_platform_data.py::test_function_name

# Run tests in parallel.
$ uv run --group test pytest -n auto
```

### Type checking

```shell-session
$ uv sync --frozen --all-extras --all-groups
$ uvx --exclude-newer '1 week' repomatic run ty
```

Pass no file list. The tool runner resolves ty's targets from the repository's Python file inventory, which covers `extra_platforms`, `tests` and `docs`. The Lint workflow also runs `repomatic run ty` with no file list, so naming a single package here would type-check less than CI does. ty reads the types of each dependency from the project virtualenv, so sync every group first, as the Lint workflow does: a missing group turns its imports into `import-not-found` errors. CI pins `repomatic` to the release that its `uses:` refs name.

### Documentation

Build Sphinx documentation locally, on Python 3.12 or newer (the floor the `docs` group sets):

```shell-session
$ uv run --frozen --group docs -- sphinx-build -b html --fail-on-warning ./docs ./docs/_build
```

## Architecture

### Core classes

All core classes are defined in `trait.py`:

```
Trait - Base class for all detectable traits
├── Architecture - CPU architectures
├── Platform - Operating systems
├── Shell - Command-line shells
├── Terminal - Terminal emulators
├── CI - CI/CD systems
└── Agent - AI coding agents

Group - Collection of Traits with set-like operations (group.py)
```

### Module layout

| Module                 | Purpose                                                                                                          |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `__init__.py`          | Public API re-exports                                                                                            |
| `trait.py`             | Base classes: `Trait`, `Architecture`, `Platform`, `Shell`, `Terminal`, `CI`, `Agent`                            |
| `detection.py`         | All `is_<id>()` detection functions, `current_*()` resolvers, `machine_architecture()` and `invalidate_caches()` |
| `group.py`             | `Group` class, `reduce()`, `traits_from_ids()`, `groups_from_ids()`                                              |
| `architecture_data.py` | All `Architecture` instances (X86_64, AARCH64, etc.)                                                             |
| `platform_data.py`     | All `Platform` instances (MACOS, UBUNTU, WINDOWS, etc.)                                                          |
| `platform_info.py`     | Version, codename and CPE metadata behind `Platform.info()`                                                      |
| `shell_data.py`        | All `Shell` instances (BASH, ZSH, FISH, etc.)                                                                    |
| `terminal_data.py`     | All `Terminal` instances (KITTY, ALACRITTY, TMUX, etc.)                                                          |
| `ci_data.py`           | All `CI` instances (GITHUB_CI, GITLAB_CI, etc.)                                                                  |
| `agent_data.py`        | All `Agent` instances (CLAUDE_CODE, CLINE, CURSOR, etc.)                                                         |
| `group_data.py`        | All `Group` instances and ID collections                                                                         |
| `pytest.py`            | Generates `@skip_<id>` and `@unless_<id>` decorators                                                             |
| `__main__.py`          | `extra-platforms` console script and `python -m extra_platforms` entry point                                     |
| `_deprecated.py`       | Alias registry behind the `DeprecationWarning` shims for renamed symbols                                         |
| `_docs.py`             | Documentation-build-only table and diagram generators; needs the `docs` group                                    |
| `_docstrings.py`       | Attribute-docstring extraction that fills each trait and group `__doc__`                                         |
| `_process_tree.py`     | Walk of the parent process tree (`/proc`, `ps`, Win32) behind shell detection                                    |
| `_types.py`            | Type aliases                                                                                                     |
| `_utils.py`            | Internal utilities                                                                                               |
| `_windows.py`          | Win32 parent-process-tree helpers, imported lazily and only on Windows                                           |

### Detection pattern

Each trait has a corresponding `is_<id>()` function in `detection.py`. The `Trait.current` property does not reach that function by attribute: on each read, it looks `Trait.detection_func_id` (`is_<id>`) up in `detection._detection_registry`, and raises `NotImplementedError` when the key is missing. Patching the module-level `detection.is_<id>` therefore leaves `Trait.current` unchanged: replace the registry entry instead. The property caches nothing itself: the detection function does.

### Dynamic code generation

- `detection.py` generates one detection function per group at import time, registers each one in `detection._detection_registry`, and declares it as a type stub under `TYPE_CHECKING`; `__init__.py` re-exports them. A group function runs the detection functions of its own members, and no other. The name comes from `Group.detection_func_id`, not from the raw ID: an `all_*` group becomes `is_any_<singular>()` (`ALL_ARM` gives `is_any_arm()`) and a `*_without_*` group becomes `is_*_not_*()` (`UNIX_WITHOUT_MACOS` gives `is_unix_not_macos()`)
- `pytest.py` generates `skip_<id>` and `unless_<id>` decorators for all traits and groups

## Documentation requirements

### Scope of `AGENTS.md` versus `readme.md`

- **`AGENTS.md`**: contributor and Claude-focused directives, covering code style, testing guidelines, design principles, and internal development guidance.
- **`readme.md`**: user-facing documentation, covering installation, usage, and the public API.

When adding new content, decide whether it helps end users (`readme.md`) or contributors and Claude working on the codebase (`AGENTS.md`).

Update `readme.md` whenever you add or change a public API, class, or function.

## Code style

### Imports

Imports go at the top of the file. A function-level import is a deliberate exception to the general rule against local imports, accepted for two reasons:

- To break an import cycle around the registries. Each `*_data.py` registry imports `trait.py` or `group.py` to build its instances. A registry import at the top of `trait.py` or `group.py` therefore fails as circular. Both import a registry, or `detection.py`, inside the function that needs it. `detection.py` and `_process_tree.py` import the registries at the top: nothing they load imports them back. The registries themselves hold no function-level import: see [§ Data registry priority](#data-registry-priority).
- To keep a module off the import path of the package. `import extra_platforms` must stay cheap. A module that only a rare code path needs is imported in that path, like `subprocess`, `shutil` and `logging`. `tests/test_root.py::test_subprocess_and_shutil_are_not_imported_at_module_level` guards the first two.

`typing` stays out of the runtime imports, which shortens the cold import of the package. Import from it under `TYPE_CHECKING` only, `TypeVar` included. A dataclass reads a `ClassVar` field at runtime, so a trait or group class passes its class-level metadata as class keyword arguments instead, like `class CI(Trait, type_name="CI system")`. `tests/test_root.py::test_typing_is_not_imported` guards it.

## Testing guidelines

- Use `@pytest.mark.parametrize` when testing the same logic across multiple traits or groups.
- Enforce naming conventions for traits and groups via tests.
- **`@pytest.mark.once` is not used here yet.** Upstream repomatic tags matrix-insensitive tests with a custom `once` marker, filters them out of the main matrix, and runs them on a single runner. Nearly every test here exercises platform-sensitive behavior worth running on every cell. Adopt the full convention (marker in `[tool.pytest].markers`, `-m` filters in `tests.yaml`) the day a genuinely matrix-insensitive test appears.
- **Pytest flags needing an optional plugin belong in workflow steps, not `[tool.pytest].addopts`.** This departs from the generic rule, which puts `--numprocesses` in `addopts`. Here `tests.yaml` passes the xdist flags (`--numprocesses`, `--dist`) instead, so a from-source packager build (Guix, Nixpkgs, ...) can run a plain `pytest` without having to supply `pytest-xdist` just to start. `addopts` carries only flags that need no extra dependency.
- **Write conformance tests when fixing a class of bugs.** Iterate over every member of the set (traits, groups, detection functions, data files) and assert the property uniformly. Model: `tests/test_group_data.py::test_each_trait_in_exactly_one_canonical_group`.

## Design principles

### Data registry priority

The `*_data.py` files (trait and group definitions) should be clean and easy to maintain. It is acceptable to use indirections elsewhere, like function-level imports, to achieve this.

### Platform granularity

- **Independent derivative distributions** get a dedicated `Platform` object, even when they build on a parent distribution. Ubuntu, Kali, Linux Mint, Raspbian and PikaOS are all Debian derivatives, but each is managed by its own organization.
- **Channels, variants and flavors of the same distribution**, managed by the same organization or maintainers as the parent, share the parent's platform object: match their `os-release` ID in the parent's detection function, like `is_opensuse()` matching every `opensuse-*` channel (Tumbleweed, Leap, Slowroll, MicroOS, ...). `os_release_id()` returns the raw sub-variant ID untouched, so `Platform.info()` still exposes the exact flavor.

The canonical statement of this policy lives in the `platform_data.py` module docstring.

### API documentation lives on the guide pages

Each guide page is the documented home of the objects it covers: `architectures.md` documents every `Architecture` instance, `detection.md` every detection function, `trait.md` the trait classes. `extra_platforms.md` documents no member of the package: it renders the package docstring and `:no-index:` stubs of its submodules. The `sphinx-docs` agent of repomatic puts each module on an API page of its own. It exempts a self-contained library like this one, where a reader finds each object on the page that explains it. `Trait.doc_page`, `Group.doc_page` and `tests/test_sphinx_crossrefs.py` encode this layout: do not split the API out.

### Icon conventions

Icons are inspired by [Starship](https://starship.rs/) and [NerdFonts](https://www.nerdfonts.com/). Each trait and group has a single-glyph icon (1–2 Python `len()` characters, accounting for variation selectors like `U+FE0F`).

**General rules:**

- Icons must be unique across all traits and groups, with two exceptions. A canonical group may share its icon with its members, but only if *all* members use that same icon (all ARM architectures share `📱` with the `ALL_ARM` group). Traits may also share an icon between themselves, provided no group uses that icon and every sharer belongs to the same canonical group (`🎩` is both Fedora and RHEL): see the **Traits** rules below for when to do so.
- Never use a multi-character suffix like `+` to derive a group icon from a related icon.
- When proposing a new icon, always check for conflicts against existing traits *and* groups.

**Traits** use pictographic, brand-representative icons:

- Prefer mascots, logos, or symbols associated with the project (`🍎` macOS, `😈` FreeBSD, `🐙` GitHub Actions, `🎩` Fedora/RHEL).
- Fall back to a thematic pictographic emoji when no obvious brand symbol exists (`🌅` SunOS, `🦬` GNU/Hurd).
- Fall back to a [NerdFont](https://www.nerdfonts.com) glyph when neither exists (`` AlmaLinux, `` Nobara, `` Solus). Such a glyph renders only in a patched font, so reach for it last, and record its NerdFont name, codepoint and cheat-sheet link in the trait docstring.
- Traits in the same canonical group may share the same icon when they are closely related variants (`📱` for all ARM architectures, `🔲` for all MIPS, `☀️` for SPARC/SPARC64).

**Groups** use boxy, abstract, or geometric icons:

- Prefer enclosed or squared letters and geometric symbols: `🅱️`, `🅲`, `🅟`, `Ⓑ`, `▦`.
- Arrows and mathematical symbols work well: `⬆️`, `⬇️`, `⨷`, `⨂`, `≚`, `≛`, `♺`.
- Superscript and subscript characters for numeric concepts: `⁶⁴`, `³²`.
- Stylized letters for named families: `𝐕` (System V), `𝘅` (x86), `Ⅴ` (RISC-V).
- Emoji are acceptable for top-level "all" groups: `🏛️` (all architectures), `⚙️` (all platforms), `🐚` (all shells).

### Ordering and uniqueness

- **Trait category ordering**: when trait categories appear together (in code sections, imports, collections, documentation, tests), they must follow this canonical order: **Architecture → Platform → Shell → Terminal → CI → Agent**. This applies to class definitions, detection function sections, group collections, `__all__` exports, documentation pages, and test files.
- All IDs must be unique across traits and groups.
- High-level objects in data files must be sorted alphabetically by ID.
- Tests should verify this ordering.

### Caching

- Detection functions are cached with the `@cache` decorator.
- Use `invalidate_caches()` to reset all cached detection results.

### Optional dependencies

Pytest integration requires the `extra_platforms[pytest]` extra.
