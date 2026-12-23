# Changelog

## [`15.2.1.dev0` (unreleased)](https://github.com/kdeldycke/extra-platforms/compare/v15.2.0...main)

> [!WARNING]
> This version is **not released yet** and is under active development.

## [`15.2.0` (2026-12-23)](https://github.com/kdeldycke/extra-platforms/compare/v15.1.0...v15.2.0)

> [!NOTE]
> `15.2.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/15.2.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v15.2.0).

- Add Linux distribution platforms `ALPAQUITA`, `AOSC`, `AZURELINUX`, `BAZZITE`, `BLUEFIN`, `ELEMENTARY`, `GARUDA`, `INSTANTOS`, `KDE_NEON`, `OPENCLOUDOS`, `OPENEULER`, `PALDO`, `POP_OS`, `UOS` and `ZORIN`, each detected by its `os-release` ID.
- Add the `HARDENEDBSD` platform, detected by its `os-release` ID: `is_freebsd()` no longer matches a HardenedBSD host.
- Add the `EMSCRIPTEN`, `IOS` and `REDOX` platforms, detected by `sys.platform`.
- Add the `ZENWALK` platform, detected by its `/etc/zenwalk-version` file: `is_slackware()` no longer matches a Zenwalk host.
- Add the `DARWIN` group of `IOS` and `MACOS`, and the `BSD_WITHOUT_DARWIN` and `UNIX_WITHOUT_DARWIN` groups that exclude it: `BSD_WITHOUT_MACOS` and `UNIX_WITHOUT_MACOS` include `IOS`.

## [`15.1.0` (2026-12-19)](https://github.com/kdeldycke/extra-platforms/compare/v15.0.1...v15.1.0)

> [!NOTE]
> `15.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/15.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v15.1.0).

- Add Gravity Linux platform detection: `GRAVITY` / `is_gravity()` (via `ID=gravity` in `os-release`).
- Add Arch Linux ARM platform detection: `ARCHARM` / `is_archarm()` (via `ID=archarm` in `os-release`).

## [`15.0.1` (2026-12-08)](https://github.com/kdeldycke/extra-platforms/compare/v15.0.0...v15.0.1)

> [!NOTE]
> `15.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/15.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v15.0.1).

- Detect Fedora Asahi Remix as `FEDORA`: `is_fedora()` now matches every `fedora-*` remix ID, not only `fedora`. Closes [#780](https://github.com/kdeldycke/extra-platforms/issues/780)

## [`15.0.0` (2026-12-03)](https://github.com/kdeldycke/extra-platforms/compare/v14.0.1...v15.0.0)

> [!NOTE]
> `15.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/15.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v15.0.0).

- **Breaking:** Detect the architecture of the interpreter: a 32-bit Python on a 64-bit ARM or x86 kernel is now `ARMV8L` or `I686`, and an x64 Python on Windows for ARM is `X86_64`. Use `machine_architecture()` for the architecture of the machine.
- **Deprecated:** `_types._TNestedReferences`, replaced by `NestedReferences`, and the `_utils._remove_blanks()` and `_utils._recursive_update()` helpers, which now warn. `16.0.0` removes all three.
- Add webOS platform detection: `WEBOS` and `is_webos()` match the `ID=starfish` of LG TVs, and `Platform.info()` reports their codename from `/etc/starfish-release`.
- Add Omarchy platform detection: `OMARCHY` and `is_omarchy()` match the `ID=omarchy` of its `os-release` file.
- Add `machine_architecture()`, which returns the architecture of the machine, and report it in the `extra-platforms` CLI and its `--json` output.
- Add the `NestedReferences` type alias, for the nested trait and group references that `Group` methods and `reduce()` accept.
- Log an unrecognized terminal at `INFO` instead of `WARNING` when a CI system is detected or the `CI` variable is set.
- Point the `CIRRUS_CI` and `CLEARLINUX` URLs to GitHub.
- Accept pytest `7.3.2` and newer in the `pytest` extra, instead of `8.4` and newer.
- Document the PEP 740 attestations of the PyPI distributions on the install page.
- Publish a sitemap and a 404 page with the documentation, and render its CLI samples live at build time.
- Test the sdist in one CI cell, outside a git checkout, on the newest dependency releases.
- Remove the retired `macos-14` runner from the test matrix.

## [`14.0.1` (2026-10-31)](https://github.com/kdeldycke/extra-platforms/compare/v14.0.0...v14.0.1)

> [!NOTE]
> `14.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/14.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v14.0.1).

- Fix `test_typing_is_not_imported` failing on CPython 3.13.13 and later 3.13 releases. Closes [#745](https://github.com/kdeldycke/extra-platforms/issues/745)

## [`14.0.0` (2026-10-31)](https://github.com/kdeldycke/extra-platforms/compare/v13.13.0...v14.0.0)

> [!NOTE]
> `14.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/14.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v14.0.0).

- **Breaking:** Drop Python 3.10, past its end of life: `extra-platforms` now needs Python 3.11 or newer.
- **Breaking:** Remove the deprecated aliases `EXTRA_GROUPS`, `NON_OVERLAPPING_GROUPS`, `GUIX_BUILD`, `TUMBLEWEED`, `is_guix_build()`, `is_tumbleweed()` and their `skip_*` and `unless_*` decorators. Use `NON_CANONICAL_GROUPS`, `CANONICAL_GROUPS`, `HERMETIC_BUILD` and `OPENSUSE` instead.
- **Breaking:** `is_unknown()`, `@skip_unknown` and `@unless_unknown` now match when a trait category resolves to its unknown trait, instead of never.
- **Breaking:** `Trait.aliases` is now a `tuple` of strings, like `Shell.executables`, instead of a `frozenset`.
- **Breaking:** `symbol_id`, `detection_func_id`, `skip_decorator_id` and `unless_decorator_id` are now properties, absent from `dataclasses.fields()` and `dataclasses.asdict()`.
- Accept the class metadata of a `Trait` or `Group` subclass as class keyword arguments, like `class Fruit(Trait, type_name="fruit")`.
- Accept a trait ID in any case, or an alias, in `Group.remove()`, `Group.discard()` and `Group.pop()`, like in `Group.add()`.
- Run a group detection function on its own members only: `is_any_windows()` no longer spawns `ps` on macOS.
- Stop importing `typing` at runtime, which shortens the cold import of the package.
- Require `pytest` `8.4` or newer in the `pytest` extra.
- Fix `Group.add()` adding only the first member of a group whose ID it received: it now raises `ValueError`.
- Fix `Group.remove()` and `Trait.groups` matching a trait that only shares its ID with a group member.
- Fix `reduce()` returning the empty groups of its `target_pool`.
- Fix the PyPI sdist missing `AGENTS.md` and `.github/code-of-conduct.md`, which the documentation includes.
- Document installation from MacPorts.

## [`13.13.0` (2026-10-25)](https://github.com/kdeldycke/extra-platforms/compare/v13.12.0...v13.13.0)

> [!NOTE]
> `13.13.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.13.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.13.0).

- Detect Artix Linux through the `artix` ID its own `/etc/os-release` carries. Closes [#720](https://github.com/kdeldycke/extra-platforms/issues/720).
- Detect a Linux distribution with an unrecognized `os-release` ID as `GENERIC_LINUX` instead of `UNKNOWN_PLATFORM`, so it stays in the `LINUX` group.
- Fix platform detection raising on an `os-release` file that cannot be read, holds invalid UTF-8 or leaves a quote unclosed.
- Fix shell detection raising where it reads the process tree from `ps`, like on macOS, when a process argument holds invalid UTF-8.
- Fix the warning for a trait alias like `amd64` pointing inside the package instead of at the line that used it.
- Fix reading the docstring of a trait or group raising `TypeError` when its data module has no `__file__`.
- Fix the documentation examples of `reduce()` and `Architecture.info()`, which showed output the current code does not produce.
- Measure test coverage with `coverage run` instead of `pytest-cov`, which the `test` dependency group no longer installs.
- Fix the test suite aborting with `Different tests were collected` under `pytest-xdist` when `pytest-randomly` is disabled.

## [`13.12.0` (2026-10-12)](https://github.com/kdeldycke/extra-platforms/compare/v13.11.0...v13.12.0)

> [!NOTE]
> `13.12.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.12.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.12.0).

- Generate the docstring of a trait or group on its first read instead of building all of them when the package is imported, which halves the import time.
- Import `subprocess` and `shutil` only in the two detection paths that spawn a process.
- Fix `generate_docstring()` raising `ModuleNotFoundError` on a trait or group whose class is defined outside the package.

## [`13.11.0` (2026-10-01)](https://github.com/kdeldycke/extra-platforms/compare/v13.10.1...v13.11.0)

> [!NOTE]
> `13.11.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.11.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.11.0).

- Add a `release` key to `Platform.info()`, holding the product release on Windows, like `11`, and `None` on other platforms.
- Detect the Korn shell from its `ksh93` binary, which Fedora and illumos link `ksh` to.
- Detect BusyBox's shell as `ash`, through Alpine's `/bin/sh` and `/bin/ash` links or `busybox sh`, instead of matching no shell.
- Report the shell behind a bare `sh` on illumos, `ksh93`, and its path.
- Log an unrecognized terminal at `INFO` instead of `WARNING` in SSH sessions, and when `TERM` declares a dumb terminal, as NixOS and FreeBSD do.
- Fix `Platform.info()` on Windows reporting the release (`11`) as `version`: it now reports the NT version with its build number, like `10.0.26100`.
- Fix `current_shell()` reporting the login shell over a nearer shell running the process, like a bash script launched from a zsh session.
- Fix the process-tree shell detection on FreeBSD and illumos, where `ps` printed the PID column alone.
- Fix `current_shell_path()` and the `path` of `Shell.info()` returning the `SHELL` path of another shell when the running one shows no path.
- Fix `is_generic_linux()` matching beside a distribution identified without `os-release`, like SliTaz, which put both platforms in `current_traits()`.
- Fix `extra-platforms` section headers whose width varied with the width of their icon.
- Fix `test_current_funcs` failing when a shell besides the running one is detected: the `SHELL` login shell, like a Debian build calling pytest from `/bin/sh`, or PowerShell from `PSModulePath` under Windows `cmd`.
- Fix `test_skip_linux`, `test_skip_macos`, `test_skip_ubuntu` and `test_skip_windows` failing on platforms other than Linux, macOS and Windows, like FreeBSD.
- Skip the Sphinx cross-reference tests when the docs dependencies are missing, instead of erroring on any system shipping `uv`, like openSUSE.

## [`13.10.1` (2026-09-19)](https://github.com/kdeldycke/extra-platforms/compare/v13.10.0...v13.10.1)

> [!NOTE]
> `13.10.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.10.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.10.1).

- Add `AIX`, `Hurd`, `Platform` and `sysinfo` to the package keywords, and the `Programming Language :: Python :: 3.15` classifier.
- Run the test suite without click-extra or `pytest-xdist`, as distribution builds do: the readme mindmap test now skips instead of stopping collection, and the `xdist_group` marker no longer warns.

## [`13.10.0` (2026-09-17)](https://github.com/kdeldycke/extra-platforms/compare/v13.9.0...v13.10.0)

> [!NOTE]
> `13.10.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.10.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.10.0).

- Add `Shell.executables` and `Shell.executable_names`: the file names a shell's binary goes by, `pwsh` and `powershell_ise` for PowerShell and `nu` for Nushell.
- Add `shell_from_path()` to resolve a shell binary path, like the value of `SHELL`, to its `Shell`.
- Fix `current_shell()`, `current_shell_path()` and `Shell.info()` overlooking a running `pwsh` or `nu` parent process, which they matched by ID alone.

## [`13.9.0` (2026-09-07)](https://github.com/kdeldycke/extra-platforms/compare/v13.8.0...v13.9.0)

> [!NOTE]
> `13.9.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.9.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.9.0).

- Detect Solus through the `solus` ID its own `/etc/os-release` carries.

## [`13.8.0` (2026-09-07)](https://github.com/kdeldycke/extra-platforms/compare/v13.7.1...v13.8.0)

> [!NOTE]
> `13.8.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.8.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.8.0).

- Detect CRUX and NuTyX, two source-based Linux distributions, through the `crux` and `nutyx` IDs their own `/etc/os-release` carries.

## [`13.7.1` (2026-09-03)](https://github.com/kdeldycke/extra-platforms/compare/v13.7.0...v13.7.1)

> [!NOTE]
> `13.7.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.7.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.7.1).

- Fix `current_platform()` raising on illumos, where `is_solaris()` matched too: illumos inherits the `Solaris-2.11` release string from OpenSolaris.
- Detect `i86pc`, the machine string Solaris and illumos report, as `X86_64` instead of an unrecognized architecture.
- Name the installer in the `ImportError` raised when the `pytest` extra is missing: it now prints `uv pip install 'extra-platforms[pytest]'`.
- Add a `benchmark` marker to `test_import_time`, so a build on a slow or emulated architecture can exclude the wall-clock budget with `-m "not benchmark"`.

## [`13.7.0` (2026-08-28)](https://github.com/kdeldycke/extra-platforms/compare/v13.6.0...v13.7.0)

> [!NOTE]
> `13.7.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.7.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.7.0).

- Identify a Linux distribution through `systemd-hostnamed` when neither `/etc/os-release` nor `/usr/lib/os-release` is readable.
- Add agent detection for OpenAI Codex, GitHub Copilot CLI, Crush, Gemini CLI and Pi: `CODEX`, `COPILOT_CLI`, `CRUSH`, `GEMINI_CLI` and `PI`.
- Report an unrecognized agent at `WARNING` level when the generic `AI_AGENT` variable is set, as `LLM` already did.
- Drop the Codecov integration and its readme badge. Coverage is now gated by a local `[tool.coverage] report.fail_under` floor.
- Sync CI workflows with repomatic `7.14.0`; no functional changes to the package.
- Document the `platform_info` module on the platforms page, covering `os_release_id()`, `linux_info()`, `macos_info()` and `windows_info()`.
- Collect the codebase's future-work notes as `todo` admonitions, surfaced on the documentation's todo-list page.

## [`13.6.0` (2026-08-03)](https://github.com/kdeldycke/extra-platforms/compare/v13.5.3...v13.6.0)

> [!NOTE]
> `13.6.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.6.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.6.0).

- Add AlmaLinux platform detection: `ALMALINUX` / `is_almalinux()` (via `ID=almalinux` in `os-release`).
- Add EndeavourOS platform detection: `ENDEAVOUROS` / `is_endeavouros()` (via `ID=endeavouros` in `os-release`). Closes [#658](https://github.com/kdeldycke/extra-platforms/issues/658).
- Unrecognized shell, terminal, CI and agent warnings now report the environment variables (`SHELL`, `TERM`, `CI`, `LLM`, ...) each is detected from, not just the architecture/platform primitives.

## [`13.5.3` (2026-08-02)](https://github.com/kdeldycke/extra-platforms/compare/v13.5.2...v13.5.3)

> [!NOTE]
> `13.5.3` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.5.3/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.5.3).

- Sync CI tooling, workflow pins and dependency floors with the latest repomatic release; no functional changes to the package.

## [`13.5.2` (2026-08-01)](https://github.com/kdeldycke/extra-platforms/compare/v13.5.1...v13.5.2)

> [!NOTE]
> `13.5.2` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.5.2/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.5.2).

- Reorganize the installation page: quick start first, then `uvx` try-it tabs, install methods, the Python compatibility matrix and the dependency graph.
- Register MyST heading anchors so in-page documentation links resolve at build time.
- Render the CLI `--help` screen live in the documentation so its option list can't drift from the code.

## [`13.5.1` (2026-07-27)](https://github.com/kdeldycke/extra-platforms/compare/v13.5.0...v13.5.1)

> [!NOTE]
> `13.5.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.5.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.5.1).

- Skip `test_github_runner_detection` unless `EXTRA_PLATFORMS_TEST_MATRIX` is set, instead of whenever GitHub CI is detected, so downstream packagers building the test suite inside GitHub Actions no longer fail on the absent matrix variable.

## [`13.5.0` (2026-07-27)](https://github.com/kdeldycke/extra-platforms/compare/v13.4.0...v13.5.0)

> [!NOTE]
> `13.5.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.5.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.5.0).

- Rename the `GUIX_BUILD` CI trait to `HERMETIC_BUILD`. `GUIX_BUILD`, `is_guix_build()` and the `skip_guix_build`/`unless_guix_build` decorators still resolve to their `HERMETIC_BUILD` counterparts with a `DeprecationWarning`, and will be removed in `14.0.0`.

## [`13.4.0` (2026-07-27)](https://github.com/kdeldycke/extra-platforms/compare/v13.3.1...v13.4.0)

> [!NOTE]
> `13.4.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.4.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.4.0).

- Add `write_fake_executable()` to `extra_platforms.pytest`: a fake command for tests that drive a real subprocess, runnable even in a `/bin/sh`-less build sandbox.
- Add `@skip_hermetic_build` / `@unless_hermetic_build` as aliases of the Guix-build decorators, covering any `HOME=/homeless-shelter` build sandbox (Guix, Nixpkgs, ...).
- Ship the test suite in the PyPI sdist so downstream packagers can build and test from it; a plain `pytest` run no longer needs `pytest-cov` or `pytest-xdist`.
- Drop the `repomatic` documentation dependency: the MyST-docstrings Sphinx extension now comes from `click-extra[sphinx]>=8.5`.
- Add a "Downstream packaging" guide for distribution packagers.
- Extend the Sphinx cross-reference conformance tests to MyST-style roles in Python docstrings, previously never collected.

## [`13.3.1` (2026-07-17)](https://github.com/kdeldycke/extra-platforms/compare/v13.3.0...v13.3.1)

> [!NOTE]
> `13.3.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.3.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.3.1).

- Fix `test_current_funcs` failing under nested shells: extra shells backed by real ancestor processes (like a fish session running an OBS chroot build) are now accounted for. Addresses [#619](https://github.com/kdeldycke/extra-platforms/issues/619)
- Document detection semantics on every trait page: which traits can match simultaneously (shells, platforms, terminals), which are exclusive (architectures, CI systems, agents), and how each `current_*()` function arbitrates or reports absences.
- Skip the whole test workflow on version-bump pushes and pull requests.
- Skip the package install checks on pull requests: they exercise the released package, not the change under review.
- Run the test suite in parallel outside CI too, by moving `--numprocesses=auto` and `--dist=loadgroup` to pytest `addopts`.

## [`13.3.0` (2026-07-17)](https://github.com/kdeldycke/extra-platforms/compare/v13.2.0...v13.3.0)

> [!NOTE]
> `13.3.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.3.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.3.0).

- Deprecate the `TUMBLEWEED` platform: openSUSE Tumbleweed is now detected as `OPENSUSE`. `TUMBLEWEED`, `is_tumbleweed()` and the `skip_tumbleweed`/`unless_tumbleweed` decorators still resolve to their `OPENSUSE` counterparts with a `DeprecationWarning`, and will be removed in `14.0.0`.
- Detect all openSUSE release channels (Tumbleweed, Leap, Slowroll, MicroOS, ...) as `OPENSUSE`. Closes [#619](https://github.com/kdeldycke/extra-platforms/issues/619)
- `Platform.info()` now reports the raw `os-release` ID of distribution sub-variants in its `distro_id` field (like `ol` or `opensuse-slowroll`) instead of aliasing it to the canonical platform ID.
- Rename `NON_OVERLAPPING_GROUPS` to `CANONICAL_GROUPS` and `EXTRA_GROUPS` to `NON_CANONICAL_GROUPS`, matching the `Group.canonical` vocabulary. The old names still resolve with a `DeprecationWarning`, and will be removed in `14.0.0`.
- `Trait.info()` is now implemented by the base class with identity metadata: custom `Trait` subclasses are no longer forced to override it.
- Rename the `ALL_CI` group to "All CI systems" and `ALL_AGENTS` to "All AI coding agents", aligning with the other "all" group names.
- `current_traits()` now returns an immutable `frozenset`: mutating the previously returned `set` corrupted its cache.
- `linux_info()` now returns `None` for missing fields instead of empty strings, like `macos_info()` and `windows_info()`.
- Fix pytest decorator skip reasons mangling acronyms and brand names ("Skip cI systems" is now "Skip All CI systems").
- Fix grammar and labels of the `current_*()` multiple-match errors ("Multiple CI matches:" is now "Multiple CI systems match:").
- Fix the `cff-version` schema field in `citation.cff` being overwritten with the package version on every version bump.
- Fix stale agent tables, Sankey and mindmap diagrams in the documentation: they are now regenerated like the other trait categories.
- Document the platform granularity policy: independent derivative distributions get a dedicated platform, while channels and variants of the same distribution fold into their parent.
- Replace the hand-maintained per-architecture, per-platform, per-CI and per-agent exclusivity test blocks with generic mutual-exclusion conformance tests.
- Convert `test_platform_info.py` from test classes to parametrized top-level functions.

## [`13.2.0` (2026-07-15)](https://github.com/kdeldycke/extra-platforms/compare/v13.1.0...v13.2.0)

> [!NOTE]
> `13.2.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.2.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.2.0).

- Add PikaOS platform detection: `PIKAOS` / `is_pikaos()` (via `ID=pika` in `os-release`). Closes [#610](https://github.com/kdeldycke/extra-platforms/issues/610)
- Document installation from AUR, GNU Guix, openSUSE Tumbleweed and pkgsrc.

## [`13.1.0` (2026-07-08)](https://github.com/kdeldycke/extra-platforms/compare/v13.0.1...v13.1.0)

> [!NOTE]
> `13.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.1.0).

- Add ChromeOS platform detection: `CHROMEOS` / `is_chromeos()`, covering ChromeOS itself, ChromiumOS and derivatives like FydeOS, and the Crostini Linux container, where `current_platform()` prefers the container's own distribution, as with WSL.
- Add Clear Linux OS platform detection: `CLEARLINUX` / `is_clearlinux()` (via `ID=clear-linux-os` in `os-release`).
- Add SliTaz GNU/Linux platform detection: `SLITAZ` / `is_slitaz()` (via `/etc/slitaz-release`, as SliTaz ships no `os-release` file).
- Add Source Mage GNU/Linux platform detection: `SOURCEMAGE` / `is_sourcemage()` (via `ID=sourcemage` in `os-release`).
- Upload coverage to Codecov from one runner per OS, on the oldest and newest Python, instead of every test matrix cell.
- Drop the Codecov Test Analytics upload and the `junit.xml` report generation.
- Assert CLI behavior in CI with a declarative `click-extra` test suite (`tests/cli-test-suite.toml`), replacing the hand-rolled smoke invocations.
- Add the `macos-15-intel` runner to the test matrix.

## [`13.0.1` (2026-06-18)](https://github.com/kdeldycke/extra-platforms/compare/v13.0.0...v13.0.1)

> [!NOTE]
> `13.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.0.1).

- Add detection of macOS Golden Gate (v27.x).

## [`13.0.0` (2026-05-25)](https://github.com/kdeldycke/extra-platforms/compare/v12.0.3...v13.0.0)

> [!NOTE]
> `13.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/13.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v13.0.0).

- Add IBM i platform detection: `OS400` / `is_os400()` (via `sys.platform == "os400"`), grouped under `UNIX_LAYERS` alongside Cygwin.
- Detect the active shell (`is_powershell()`, `is_cmd()`, `is_bash()`, `current_shell()`) by walking the parent process tree, now covering Windows, macOS, the BSDs, illumos, Solaris, and AIX/IBM i instead of Linux only.
- Add `current_shell_path()` returning the running shell's executable path; `Shell.info()` now reports that binary in its `"path"` field instead of always the `SHELL` login shell.
- Detect interpreter-hosted shells like Xonsh, which appear as `python` in the process tree, via a new `interpreter` field on `Shell`.
- Recognize shells running under a user-mode CPU emulator by stripping a leading `qemu-{arch}` or `rosetta` wrapper from the process tree.
- Render GitHub-style alerts as admonitions in the documentation (requires `myst-parser>=5.1`).
- Drop the `types-requests` typing stub and the `typing` dependency group; require `requests>=2.34`, which ships inline type hints.

## [`12.0.3` (2026-04-29)](https://github.com/kdeldycke/extra-platforms/compare/v12.0.2...v12.0.3)

> [!NOTE]
> `12.0.3` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/12.0.3/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v12.0.3).

- Tolerate missing shells in `test_skip_all_shells`, `test_skip_bash`, and `test_skip_powershell` on sandboxed builders where no shell is detected.

## [`12.0.2` (2026-04-28)](https://github.com/kdeldycke/extra-platforms/compare/v12.0.1...v12.0.2)

> [!NOTE]
> `12.0.2` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/12.0.2/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v12.0.2).

- Move `--cov`, `--cov-report=term`, `--numprocesses=auto`, and `--dist=loadgroup` from `addopts` to the CI workflow, dropping `pytest-cov` and `pytest-xdist` as unconditional test dependencies for downstream packagers.
- Avoid spurious `cmd /c ver` subprocess calls on Windows when detecting non-Windows platforms (`is_macos()`, `is_illumos()`, `is_solaris()`, `is_sunos()`, `is_wsl1()`, `is_wsl2()`), fixing suites that globally patch `subprocess.run`.
- Improve test portability under sandboxed builds: add a `network` marker to `test_pyproject_classifiers`, and tolerate missing shells in shell-detection tests.

## [`12.0.1` (2026-04-26)](https://github.com/kdeldycke/extra-platforms/compare/v12.0.0...v12.0.1)

> [!NOTE]
> `12.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/12.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v12.0.1).

- Defer `logging` and `warnings` imports out of the cold-load path to speed up `import extra_platforms` on slow architectures. Closes [#494](https://github.com/kdeldycke/extra-platforms/issues/494)
- Loosen the `test_import_time` threshold from 500 ms to 1000 ms for slower architectures.

## [`12.0.0` (2026-04-24)](https://github.com/kdeldycke/extra-platforms/compare/v11.1.0...v12.0.0)

> [!NOTE]
> `12.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/12.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v12.0.0).

- Add `SH` (Bourne Shell) trait and `is_sh()` detection function.
- Add `GUIX_BUILD` CI trait and `is_guix_build()` detection function.
- Add `--json`, `--version`, and `--help` options to the CLI; `--json` outputs all detected traits and groups for scripting.
- Overhaul shell detection: `current_shell()` now disambiguates via startup env vars, then the `/proc` parent process tree, then `SHELL`, fixing CI runners where `SHELL=/bin/sh` differs from the running shell.
- Resolve symlinks in `SHELL` before identifying the shell (so `/bin/sh` resolving to `/bin/bash` detects bash), and treat `SH` as a low-specificity fallback; add `is_bourne_shells()` to check for a Bourne-compatible interface.
- Add a `version_env_var` field to `Shell` recording each shell's startup environment variable (like `BASH_VERSION`).

## [`11.1.0` (2026-04-21)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.5...v11.1.0)

> [!NOTE]
> `11.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.1.0).

- Add NixOS platform detection.
- Convert Python docstrings to MyST markdown; render them with the `repomatic.myst_docstrings` Sphinx extension.
- Expand CI test matrix to cover Ubuntu 22.04, Ubuntu 22.04 ARM, macOS 14, macOS 15, and Windows 2022.

## [`11.0.5` (2026-04-03)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.4...v11.0.5)

> [!NOTE]
> `11.0.5` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.5/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.5).

- Add project logo and banner. Closes [#522](https://github.com/kdeldycke/extra-platforms/issues/522)
- Fix broken `pipx` documentation link. Closes [#386](https://github.com/kdeldycke/extra-platforms/issues/386)
- Enable `check_untyped_defs` in mypy configuration. Fix all resulting type errors.

## [`11.0.4` (2026-03-30)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.3...v11.0.4)

> [!NOTE]
> `11.0.4` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.4/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.4).

- Add Void Linux platform detection. Closes [#523](https://github.com/kdeldycke/extra-platforms/issues/523)
- Suppress false-positive link checker failures for sites that block bots.

## [`11.0.3` (2026-03-23)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.2...v11.0.3)

> [!NOTE]
> `11.0.3` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.3/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.3).

- Add type stubs for dynamically generated `is_*()` group detection functions.
- Exclude `windows-11-arm` + Python 3.10 from test matrix (no native ARM64 build).
- Add Windows ARM64 workaround to force native Python instead of x86 emulation.
- Migrate Codecov integration from `codecov-action` to `codecov-cli`.
- Enable parallel test execution by default via `--numprocesses=auto` in pytest `addopts`.

## [`11.0.2` (2026-03-04)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.1...v11.0.2)

> [!NOTE]
> `11.0.2` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.2/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.2).

- Raise import time test threshold from 200 ms to 500 ms to accommodate slower architectures like i586. Closes #494.

## [`11.0.1` (2026-03-04)](https://github.com/kdeldycke/extra-platforms/compare/v11.0.0...v11.0.1)

> [!NOTE]
> `11.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.1).

- Cache AST parse results per module in docstring generation, reducing `import extra_platforms` from ~120 ms to ~34 ms.

## [`11.0.0` (2026-02-28)](https://github.com/kdeldycke/extra-platforms/compare/v10.0.0...v11.0.0)

> [!NOTE]
> `11.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/11.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v11.0.0).

- Switch license from GPL-2.0+ to Apache-2.0. Closes #488.

## [`10.0.0` (2026-02-27)](https://github.com/kdeldycke/extra-platforms/compare/v9.2.0...v10.0.0)

> [!NOTE]
> `10.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/10.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v10.0.0).

- Replace `distro` dependency with built-in `/etc/os-release` parser, making the package dependency-free. macOS `Platform.info()` now returns `distro_id: None` instead of `distro_id: "darwin"`.
- Add new `Agent` trait type for detecting AI coding agents.
- Add 3 agent definitions: `CLAUDE_CODE`, `CLINE`, `CURSOR`.
- Add `current_agent()` detection function.
- Add agent group: `ALL_AGENTS`.
- Add `@skip_<agent>` and `@unless_<agent>` pytest decorators for all agents and agent groups.
- Add `GENERIC_LINUX` platform for Linux environments where `distro` cannot identify the specific distribution (e.g., minimal containers or build chroots without `/etc/os-release`). Closes #479.
- Show detected agent in `extra-platforms` CLI output.
- Use `TERM`, `CI`, and `LLM` environment variables to distinguish unrecognized terminals, CI systems, and agents from absent ones.

## [`9.2.0` (2026-02-16)](https://github.com/kdeldycke/extra-platforms/compare/v9.1.0...v9.2.0)

> [!NOTE]
> `9.2.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/9.2.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v9.2.0).

- Add new `Terminal` trait type for detecting terminal emulators. Closes #459.
- Add 20 terminal definitions: `ALACRITTY`, `APPLE_TERMINAL`, `CONTOUR`, `FOOT`, `GHOSTTY`, `GNOME_TERMINAL`, `GNU_SCREEN`, `HYPER`, `ITERM2`, `KITTY`, `KONSOLE`, `RIO`, `TABBY`, `TILIX`, `TMUX`, `VSCODE_TERMINAL`, `WEZTERM`, `WINDOWS_TERMINAL`, `XTERM`, `ZELLIJ`.
- Add `current_terminal()` detection function.
- Add terminal groups: `ALL_TERMINALS`, `GPU_TERMINALS`, `MULTIPLEXERS`, `NATIVE_TERMINALS`, `WEB_TERMINALS`.
- Add `@skip_<terminal>` and `@unless_<terminal>` pytest decorators for all terminals and terminal groups.
- Display all detected traits and groups in `extra-platforms` CLI.
- Fix emoji column alignment in CLI.

## [`9.1.0` (2026-02-15)](https://github.com/kdeldycke/extra-platforms/compare/v9.0.0...v9.1.0)

> [!NOTE]
> `9.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/9.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v9.1.0).

- Add `extra-platforms` CLI command.
- Skip Nuitka binary builds.
- Add new `ALPINE`, `KALI`, `MANJARO`, `OPENWRT` platform definitions.
- Replace filesystem-based shell detection with parent process tree walking via `/proc` on Linux.
- Make `is_powershell()` detection cross-platform (Linux, macOS, Windows) via `PSModulePath` environment variable and process tree inspection.
- Fix CLI crash on Windows due to `cp1252` encoding not supporting Unicode output.
- Tweak some icons.
- Add issue template with detection results reporting.

## [`9.0.0` (2026-02-12)](https://github.com/kdeldycke/extra-platforms/compare/v8.0.0...v9.0.0)

> [!NOTE]
> `9.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/9.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v9.0.0).

- Add new `Shell` trait type for detecting command-line interpreters.
- Add 12 shell definitions: `ASH`, `BASH`, `CMD`, `CSH`, `DASH`, `FISH`, `KSH`, `NUSHELL`, `POWERSHELL`, `TCSH`, `XONSH`, `ZSH`.
- Add `current_shell()` detection function.
- Add shell groups: `ALL_SHELLS`, `BOURNE_SHELLS`, `C_SHELLS`, `OTHER_SHELLS`, `WINDOWS_SHELLS`.
- Add `@skip_<shell>` and `@unless_<shell>` pytest decorators for all shells and shell groups.
- Fix icons conflicts.
- Fix crash in compiled binaries (Nuitka, PyInstaller, cx_Freeze) caused by missing source files for docstring extraction.
- Force Sphinx documentation builds to use Python >= 3.12 via `[tool.uv.dependency-groups]`.
- Remove all deprecated backward-compatibility aliases:
  - Remove `ALL_PLATFORM_IDS` (use `ALL_TRAIT_IDS`).
  - Remove `ALL_PLATFORMS_WITHOUT_CI` (use `ALL_PLATFORMS`).
  - Remove `UNKNOWN_LINUX` (use `UNKNOWN_PLATFORM`).
  - Remove `ANY_ARM`, `ANY_MIPS`, `ANY_SPARC`, `ANY_WINDOWS` (use `ALL_ARM`, `ALL_MIPS`, `ALL_SPARC`, `ALL_WINDOWS`).
  - Remove `OTHER_UNIX` (use `OTHER_POSIX`).
  - Remove `current_os()` (use `current_platform()`).
  - Remove `current_platforms()` (use `current_traits()`).
  - Remove `platforms_from_ids()` (use `traits_from_ids()`).
  - Remove `is_unknown_linux()` (use `is_unknown_platform()`).
  - Remove `is_all_architectures()`, `is_all_platforms()`, `is_all_ci()`, `is_all_traits()` (use `is_any_architecture()`, `is_any_platform()`, `is_any_ci()`, `is_any_trait()`).
  - Remove `is_all_platforms_without_ci()` (use `is_any_platform()`).
  - Remove `is_ci()` (use `is_any_ci()`).
  - Remove `is_other_unix()` (use `is_other_posix()`).
  - Remove `is_bsd_without_macos()` (use `is_bsd_not_macos()`).
  - Remove `is_unix_without_macos()` (use `is_unix_not_macos()`).
  - Remove `Group._extract_members()` and `Group._extract_platforms()` (use `extract_members()`).
  - Remove deprecated module shims for `extra_platforms.platform` and `extra_platforms.operations`.
- Remove `_deprecated.py` module.

## [`8.0.0` (2026-02-02)](https://github.com/kdeldycke/extra-platforms/compare/v7.0.0...v8.0.0)

> [!NOTE]
> `8.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/8.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v8.0.0).

- Add `aliases` field to `Trait` class, allowing alternative IDs that resolve to the canonical ID.
- Add aliases for common architecture names:
  - `arm64` → `aarch64`
  - `amd64` → `x86_64`
  - `armhf`, `armv7` → `armv7l`
  - `i486` → `i386`
  - `powerpc64le`, `ppc64el` → `ppc64le`
- Emit a `UserWarning` when an alias is used, encouraging use of the canonical ID.
- Change `Trait.aliases` type from `tuple` to `frozenset` for better semantics.
- Add new `BIG_ENDIAN` and `LITTLE_ENDIAN` groups to classify architectures by endianness, with `is_big_endian()` and `is_little_endian()` detection functions.
- Remove `operations.py` and move content to `group` and `group_data` modules.
- Rename `Group._extract_members()` to `extract_members()` and make it public.
- Simplify `reduce()` algorithm from brute-force enumeration to a greedy approximation for better performance.
- Move `current_*()` and `is_unknown_*()` functions to `detection.py` module.
- Create new `platform_info.py` module for platform-specific info gathering.
- Add `claude.md` documentation file.

## [`7.0.0` (2026-01-18)](https://github.com/kdeldycke/extra-platforms/compare/v6.0.0...v7.0.0)

> [!NOTE]
> `7.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/7.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v7.0.0).

- Add new `ARMV5TEL` architecture.
- Add new `DRAGONFLY_BSD`, `HAIKU` and `ILLUMOS` platforms.
- Add new `ARCH_32_BIT`, `ARCH_64_BIT` and `UNKNOWN` groups.
- Add new detection functions:
  - `is_armv5tel()`
  - `is_dragonfly_bsd()`
  - `is_haiku()`
  - `is_illumos()`
  - `is_arch_32_bit()`
  - `is_arch_64_bit()`
  - `is_unknown()`
- Fix detection of `AARCH64` on Windows ARM runners.
- Rename `UNKNOWN_LINUX` trait to `UNKNOWN_PLATFORM`.
- Remove `UNKNOWN_ARCHITECTURE` trait from `ALL_ARCHITECTURES` group.
- Remove `UNKNOWN_LINUX` trait from `ALL_PLATFORMS` group.
- Remove `UNKNOWN_CI` trait from `ALL_CI` group.
- `current_architecture()`, `current_platform()` and `current_ci()` functions now returns `UNKNOWN_ARCHITECTURE`, `UNKNOWN_PLATFORM` and `UNKNOWN_CI` if detection fails. Add strict mode to raise an exception instead.
- Rename groups:
  - `OTHER_UNIX` → `OTHER_POSIX`
  - `ANY_ARM` → `ALL_ARM`
  - `ANY_MIPS` → `ALL_MIPS`
  - `ANY_SPARC` → `ALL_SPARC`
  - `ANY_WINDOWS` → `ALL_WINDOWS`
- Rename detection functions:
  - `is_other_unix()` → `is_other_posix()`
  - `is_all_architectures()` → `is_any_architecture()`
  - `is_all_platforms()` → `is_any_platform()`
  - `is_all_ci()` → `is_any_ci()`
  - `is_all_traits()` → `is_any_trait()`
  - `is_unknown_linux()` → `is_unknown_platform()`
  - `is_bsd_without_macos()` → `is_bsd_not_macos()`
  - `is_unix_without_macos()` → `is_unix_not_macos()`
- Re-introduce aliases removed in v6.0.0 for backward compatibility:
  - `Group._extract_platforms()` → `Group._extract_members()`
  - `is_all_platforms_without_ci()` → `is_any_platform()`
  - `is_ci()` → `is_any_ci()`
- Rename Pytest decorators:
  - `@skip/@unless_unknown_linux` → `@skip/@unless_unknown_platform`
  - `@skip/@unless_bsd_without_macos` → `@skip/@unless_bsd_not_macos`
  - `@skip/@unless_unix_without_macos` → `@skip/@unless_unix_not_macos`
- Deprecate renamed symbols and detection functions with aliases.
- Pre-compute traits and groups metadata to enforce conventions for data definitions, detection functions, Pytest decorators and document generation.
- Mark all canonical groups with the ⬥ symbol everywhere in the documentation.
- Cross-link all traits, groups and detection functions in the documentation.

## [`6.0.0` (2026-01-02)](https://github.com/kdeldycke/extra-platforms/compare/v5.1.0...v6.0.0)

> [!NOTE]
> `6.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/6.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v6.0.0).

- Add architecture detection: `aarch64`, `arm`, `armv6l`, `armv7l`, `armv8l`, `i386`, `i586`, `i686`, `loongarch64`, `mips`, `mips64`, `mips64el`, `mipsel`, `ppc`, `ppc64`, `ppc64le`, `riscv32`, `riscv64`, `s390x`, `sparc`, `sparc64`, `unknown_architecture`, `wasm32`, `wasm64`, `x86_64`.
- Architectures, platforms and CI systems are now known as *traits*.
- Add new `current_traits()` method to return all traits matching the current environment: architecture, platforms and CI systems. Deprecate `current_platforms()` in favor of it.
- Add new `current_architecture()` and `current_ci()` methods to return the current architecture and CI system.
- Rename:
  - `current_os()` to `current_platform()`.
  - `platforms_from_ids()` to `traits_from_ids()`.
  - `CI` group to `ALL_CI`. `CI` now refers to the `CI(Trait)` class.
  - `ALL_PLATFORM_IDS` constant to `ALL_TRAIT_IDS`.
  - `Group.platforms` to `Group.members`.
  - `Group.platform_ids` to `Group.member_ids`.
  - `Group._extract_platforms()` to `Group._extract_members()`
- `Group.members` is now an immutable `MappingProxyType`.
- Add more in-place operators (`|=`, `&=`, `-=`, `^=`) and set-like behavior to `Group`.
- Add `canonical` attribute to `Group`.
- Add new `ALL_ARCHITECTURES`, `ANY_ARM`, `X86`, `LOONGARCH`, `ANY_MIPS`, `POWERPC`, `RISCV`, `ANY_SPARC`, `IBM_MAINFRAME`, `WEBASSEMBLY` and `ALL_TRAITS` groups.
- Deprecate `ALL_PLATFORMS_WITHOUT_CI` group is favor of `ALL_PLATFORMS`.
- Add new `ALL_ARCHITECTURE_GROUPS`, `ALL_PLATFORM_GROUPS` and `ALL_CI_GROUPS` collections of groups.
- Remove utilization workaround for `macos-15-intel`.
- Replace deprecated `codecov/test-results-action` by `codecov/codecov-action`.
- Move auto-lock time from 8:43 to 4:43.

## [`5.1.0` (2025-12-06)](https://github.com/kdeldycke/extra-platforms/compare/v5.0.1...v5.1.0)

> [!NOTE]
> `5.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/5.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v5.1.0).

- Change Amazon Linux icon.
- Add cooldown period for dependabot and `uv.lock` updates.
- Merge all label jobs into a single one.
- Change the `test`, `typing` and `docs` extra dependency groups into development dependency groups.
- Uncap all dependencies.
- Run tests on Python `3.14t` and `3.15t` free-threaded variants.
- Run tests on `ubuntu-slim` GitHub Actions runner.
- Run docs update job on `ubuntu-slim` runner.
- Unlock a CPU core stuck at 100% utilization on `macos-15-intel`.

## [`5.0.1` (2025-11-15)](https://github.com/kdeldycke/extra-platforms/compare/v5.0.0...v5.0.1)

> [!NOTE]
> `5.0.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/5.0.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v5.0.1).

- Add detection of CachyOS. Closes #341.

## [`5.0.0` (2025-11-03)](https://github.com/kdeldycke/extra-platforms/compare/v4.1.1...v5.0.0)

> [!NOTE]
> `5.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/5.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v5.0.0).

- Relax dependencies to support Python 3.10.
- Re-introduce `tomli` dependency for Python 3.10 users.
- Skip tests on intermediate Python versions (`3.11`, `3.12` and `3.13`) to reduce CI load.

## [`4.1.1` (2025-11-02)](https://github.com/kdeldycke/extra-platforms/compare/v4.1.0...v4.1.1)

> [!NOTE]
> `4.1.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/4.1.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v4.1.1).

- Add detection of Ultramarine Linux. Closes #329.

## [`4.1.0` (2025-10-21)](https://github.com/kdeldycke/extra-platforms/compare/v4.0.0...v4.1.0)

> [!NOTE]
> `4.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/4.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v4.1.0).

- Add new `invalidate_caches()` method to invalidate internal caches used for platform detection.
- Remove dependency on `boltons`.
- Add all `Operating System ::` trove classifiers.
- Add all platform names as package keywords.

## [`4.0.0` (2025-10-21)](https://github.com/kdeldycke/extra-platforms/compare/v3.2.3...v4.0.0)

> [!NOTE]
> `4.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/4.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v4.0.0).

- Fix detection of GNU/Hurd. Closes #308.
- Move all typing-related imports behind a hard-coded `TYPE_CHECKING` guard to avoid runtime imports.
- Remove maximum capped version of all dependencies (relax all `~=` specifiers to `>=`). This gives more freedom to downstream and upstream packagers. Document each minimal version choice.
- Add official support of Python 3.14.
- Run tests on Python 3.15.
- Skip tests on Python 3.12 and 3.13 to reduce CI load.
- Use `astral-sh/setup-uv` action to install `uv` instead of manually installing it with `pip`.
- Run tests on `macos-26` and `macos-15-intel` runners.
- Remove tests on EOL'ed `windows-2019` and `macos-13`.
- Support GitHub admonitions in Sphinx/MyST documentation.

## [`3.2.3` (2025-08-05)](https://github.com/kdeldycke/extra-platforms/compare/v3.2.2...v3.2.3)

> [!NOTE]
> `3.2.3` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.2.3/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.2.3).

- Add detection of macOS Tahoe (v26.x).

## [`3.2.2` (2025-05-24)](https://github.com/kdeldycke/extra-platforms/compare/v3.2.1...v3.2.2)

> [!NOTE]
> `3.2.2` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.2.2/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.2.2).

- Fix detection of `UNKNOWN_CI`.

## [`3.2.1` (2025-05-17)](https://github.com/kdeldycke/extra-platforms/compare/v3.2.0...v3.2.1)

> [!NOTE]
> `3.2.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.2.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.2.1).

- Add convenient `ALL_PLATFORMS_WITHOUT_CI` group to exclude all CI systems from `ALL_PLATFORMS`.

## [`3.2.0` (2025-05-17)](https://github.com/kdeldycke/extra-platforms/compare/v3.1.0...v3.2.0)

> [!NOTE]
> `3.2.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.2.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.2.0).

- Add detection of CI systems: `GITHUB_CI`, `GITLAB_CI` and `UNKNOWN_CI`.
- Add new `CI` group to group all CI platforms.
- Move OS families diagrams to group documentation page.
- Remove `ALL_PLATFORMS` from Sankey diagram.
- Run tests on `windows-11-arm` runners.
- Remove tests on EOL `ubuntu-20-04`.

## [`3.1.0` (2025-03-04)](https://github.com/kdeldycke/extra-platforms/compare/v3.0.0...v3.1.0)

> [!NOTE]
> `3.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.1.0).

- Allow platform ID membership test on groups.
- Add `items()` method to `Group`.
- Allow `None` values in nested references to platforms and groups.
- Keep initial order of data from `platforms_from_ids()` and `groups_from_ids()` results.
- Allow arbitrary arguments number in `Group._extract_platforms()`.

## [`3.0.0` (2025-03-02)](https://github.com/kdeldycke/extra-platforms/compare/v2.1.0...v3.0.0)

> [!NOTE]
> `3.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/3.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v3.0.0).

- Allow set operations to resolve group and Platform IDs.
- Make resolution of platform and group IDs case-insensitive.
- Only runs website tests on Linux to prevent DOSing them.
- Drop supports for Python 3.10.
- Remove `tomli` dependency.

## [`2.1.0` (2025-02-20)](https://github.com/kdeldycke/extra-platforms/compare/v2.0.0...v2.1.0)

> [!NOTE]
> `2.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/2.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v2.1.0).

- Add new `platforms_from_ids` and `groups_from_ids` methods to retrieve platforms and groups from a collection of IDs.
- Allow a platform to be fetched by its ID from a group with the `group[platform_id]` item getter syntax.
- Add new `ALL_PLATFORM_IDS`, `ALL_GROUP_IDS` and `ALL_IDS` constants.
- Removes `ALL_OS_LABELS`.
- Add `windows-2025` to the test matrix.
- Mark Python 3.14 tests as stable.

## [`2.0.0` (2025-01-02)](https://github.com/kdeldycke/extra-platforms/compare/v1.7.0...v2.0.0)

> [!NOTE]
> `2.0.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/2.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v2.0.0).

- Add detection of Nobara.
- Fix `current_os()` to always return a single platform. Closes #158.
- Add new `current_platforms()` method to return all platforms matching the current environment.
- Generate a pair of Pytest `@skip_<id>`/`@unless_<id>` decorators for each platform and group.
- Change all group membership check utilities to be functions instead of variables. You now have to call `is_<group_id>()` instead of `is_<group_id>`.
- Cache the result of `is_<group_id>()` group membership check utilities.
- Do not call all detection heuristics on module import. Instead, call them lazily when needed.
- Make URLs required on all platforms.
- Invite users in error messages and logs to contribute back edge-cases to improve detection heuristics.
- Upload test results to coverage.

## [`1.7.0` (2024-12-03)](https://github.com/kdeldycke/extra-platforms/compare/v1.6.0...v1.7.0)

> [!NOTE]
> `1.7.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.7.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.7.0).

- Display the hierarchy of non-overlapping groups as a mindmap.
- Add URL on all platforms.
- Add detection of openSUSE Tumbleweed. Closes #133.
- Do not allow icons on platforms and groups to be empty.
- Run tests in parallel to speed up CI.

## [`1.6.0` (2024-11-11)](https://github.com/kdeldycke/extra-platforms/compare/v1.5.0...v1.6.0)

> [!NOTE]
> `1.6.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.6.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.6.0).

- Add a new `copy()` method to `Group`.
- New `target_pool` parameter on `reduce` method let you specify the subset of groups to reduce platforms to.
- Remove `CURRENT_OS_ID` and `CURRENT_OS_LABEL`.

## [`1.5.0` (2024-11-10)](https://github.com/kdeldycke/extra-platforms/compare/v1.4.0...v1.5.0)

> [!NOTE]
> `1.5.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.5.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.5.0).

- Allow union, intersection, difference and symmetric difference of `Group`.
- Implements `<=`, `<`, `>=`, `>`, `|`, `&`, `-` and `^` operators for `Group`.
- Deduplicate platforms on `Group` instantiation.
- Allow testing for membership of individual platform in `Group`.

## [`1.4.0` (2024-10-27)](https://github.com/kdeldycke/extra-platforms/compare/v1.3.1...v1.4.0)

> [!NOTE]
> `1.4.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.4.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.4.0).

- Allow set comparison between groups and single platform.
- Add detection of Tuxedo OS. Closes #93.
- Add support for Python 3.13.
- Drop supports for Python 3.9.
- Run jobs on `ubuntu-24.04` instead of `ubuntu-22.04`.
- Run tests on `macos-15`. Remove tests on `macos-12`.
- Run tests on Python 3.14-dev.

## [`1.3.1` (2024-09-18)](https://github.com/kdeldycke/extra-platforms/compare/v1.3.0...v1.3.1)

> [!NOTE]
> `1.3.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.3.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.3.1).

- Fix conflicting detection heuristics for Linux distributions. Closes #72.
- Fix fetching of macOS version for releases without build number (like `15.0`).

## [`1.3.0` (2024-09-11)](https://github.com/kdeldycke/extra-platforms/compare/v1.2.1...v1.3.0)

> [!NOTE]
> `1.3.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.3.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.3.0).

- Add detection of all versions of macOS and Windows. Closes #55.
- Drop supports for Python 3.8.
- Add `is_<group_id>` booleans to module root to test the membership of the current platform to that group.
- Rename `ALL_LINUX` group to `LINUX`.
- Rename `ALL_WINDOWS` group to `ANY_WINDOWS`.

## [`1.2.1` (2024-09-04)](https://github.com/kdeldycke/extra-platforms/compare/v1.2.0...v1.2.1)

> [!NOTE]
> `1.2.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.2.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.2.1).

- Fix changelog update.

## [`1.2.0` (2024-08-24)](https://github.com/kdeldycke/extra-platforms/compare/v1.1.1...v1.2.0)

> [!NOTE]
> `1.2.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.2.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.2.0).

- Add new `LINUX_LIKE` family that merge `ALL_LINUX` and `LINUX_LAYERS` groups.

## [`1.1.1` (2024-08-21)](https://github.com/kdeldycke/extra-platforms/compare/v1.1.0...v1.1.1)

> [!NOTE]
> `1.1.1` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.1.1/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.1.1).

- Run tests on `ubuntu-24.04` and `macos-12`.
- Add missing typed marker.

## [`1.1.0` (2024-08-20)](https://github.com/kdeldycke/extra-platforms/compare/v1.0.2...v1.1.0)

> [!NOTE]
> `1.1.0` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.1.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.1.0).

- Add documentation.
- Expose all utilities at root level.
- Split code.

## [`1.0.2` (2024-08-19)](https://github.com/kdeldycke/extra-platforms/compare/v1.0.1...v1.0.2)

> [!NOTE]
> `1.0.2` is available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.0.2/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.0.2).

- Re-release.

## [`1.0.1` (2024-08-19)](https://github.com/kdeldycke/extra-platforms/compare/v1.0.0...v1.0.1)

> [!WARNING]
> `1.0.1` is **not available** on 🐍 PyPI and 🐙 GitHub.

- Add `pytest` utilities.
- Reorganize code.
- Fix tests.

## [`1.0.0` (2024-08-19)](https://github.com/kdeldycke/extra-platforms/compare/90ddb60...v1.0.0)

> [!NOTE]
> `1.0.0` is the *first version* available on [🐍 PyPI](https://pypi.org/project/extra-platforms/1.0.0/) and [🐙 GitHub](https://github.com/kdeldycke/extra-platforms/releases/tag/v1.0.0).

- First version as a stand alone package extracted from `click-extra`.
