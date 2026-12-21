# Copyright Kevin Deldycke <kevin@deldycke.com> and contributors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from __future__ import annotations

import ast
import functools
import inspect
import logging
import re
import sys
import sysconfig
from itertools import chain, pairwise
from operator import attrgetter
from pathlib import Path
from types import SimpleNamespace

import pytest

import extra_platforms
from extra_platforms import (
    AARCH64,
    ALL_GROUPS,
    ALL_PLATFORMS,
    ALL_SHELLS,
    ALL_TRAITS,
    ALPAQUITA,
    AOSC,
    ARCH_64_BIT,
    ARCHARM,
    ARMV7L,
    ARMV8L,
    AZURELINUX,
    BASH,
    BAZZITE,
    BLUEFIN,
    ELEMENTARY,
    EMSCRIPTEN,
    FISH,
    FREEBSD,
    GARUDA,
    GRAVITY,
    HARDENEDBSD,
    I686,
    ILLUMOS,
    INSTANTOS,
    IOS,
    KDE_NEON,
    OPENCLOUDOS,
    OPENEULER,
    PALDO,
    POP_OS,
    POWERSHELL,
    REDOX,
    SH,
    SLACKWARE,
    UNKNOWN_ARCHITECTURE,
    UOS,
    X86_64,
    ZENWALK,
    ZORIN,
    ZSH,
    Group,
    Shell,
    Trait,
    _process_tree,
    current_architecture,
    current_platform,
    current_shell,
    current_shell_path,
    invalidate_caches,
    is_aarch64,
    is_arm,
    is_armv7l,
    is_bash,
    is_fedora,
    is_fish,
    is_github_ci,
    is_gitlab_ci,
    is_illumos,
    is_opensuse,
    is_oracle,
    is_solaris,
    is_webos,
    is_windows,
    is_x86_64,
    machine_architecture,
    shell_from_path,
)
from extra_platforms import (
    detection as detection_module,
)
from extra_platforms.pytest import skip_windows, unless_macos


@pytest.mark.parametrize(
    "obj",
    sorted(chain(ALL_TRAITS, ALL_GROUPS), key=attrgetter("id")),
    ids=attrgetter("id"),
)
def test_detection_trait_functions(obj: Trait | Group):
    """Every trait and group has a cached detection function in the module.

    A trait heuristic is written by hand, a group one is generated, and both are
    registered and exported at the package root.
    """
    check_func = getattr(detection_module, obj.detection_func_id)
    assert getattr(extra_platforms, obj.detection_func_id) is check_func
    assert detection_module._detection_registry[obj.detection_func_id] is check_func
    assert check_func.__name__ == obj.detection_func_id

    if isinstance(obj, Trait):
        # current property is aligned with detection function.
        assert check_func() == obj.current
    else:
        # Groups do not have a "current" property.
        assert not hasattr(obj, "current")
        # A group matches when one of its members does.
        assert check_func() == any(trait.current for trait in obj)

    assert isinstance(check_func, functools._lru_cache_wrapper)
    assert isinstance(check_func(), bool)
    # Ensure the detection function name is lowercase.
    assert obj.detection_func_id.islower()

    # Verify the docstring contains a cross-reference to the symbol.
    assert check_func.__doc__ is not None and re.search(
        rf"\{{data\}}`~?(?:extra_platforms\.)?{re.escape(obj.symbol_id)}`",
        check_func.__doc__,
    )


def test_group_detection_reads_its_members_alone(fresh_caches, monkeypatch):
    """A group detection function runs the heuristics of its own members only.

    Checking a platform group never runs a shell heuristic, whose fallback walks
    the parent process tree through a ``ps`` subprocess on macOS.
    """

    def forbidden() -> bool:
        raise AssertionError("A shell heuristic ran.")

    for shell in ALL_SHELLS:
        monkeypatch.setitem(
            detection_module._detection_registry, shell.detection_func_id, forbidden
        )
    assert isinstance(extra_platforms.is_linux(), bool)
    assert isinstance(extra_platforms.is_any_windows(), bool)


DETECTION_SECTIONS = (
    "Architecture detection heuristics",
    "Platform detection heuristics",
    "Shell detection heuristics",
    "Terminal detection heuristics",
    "CI/CD detection heuristics",
    "Agent detection heuristics",
)
"""Comment headers splitting `detection.py`, in trait category order."""


def test_detection_heuristics_sorting():
    """Each section sorts its heuristics by ID, then closes on its generic one."""
    detection_path = Path(inspect.getfile(detection_module))
    source_lines = detection_path.read_text(encoding="UTF-8").splitlines()

    starts = []
    for header in DETECTION_SECTIONS:
        found = [i for i, line in enumerate(source_lines, start=1) if header in line]
        assert len(found) == 1, f"{header!r} heads {len(found)} sections"
        starts.append(found[0])
    assert starts == sorted(starts), "Sections are out of the trait category order"

    heuristics = [
        node
        for node in ast.parse(detection_path.read_bytes()).body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("is_")
    ]
    # Every trait, unknown ones included, has exactly one heuristic.
    assert sorted(node.name for node in heuristics) == sorted(
        trait.detection_func_id for trait in ALL_TRAITS
    )

    for start, end in pairwise([*starts, len(source_lines) + 1]):
        *specific, generic = [
            node.name for node in heuristics if start <= node.lineno < end
        ]
        assert generic.startswith("is_unknown_"), (
            f"Section at line {start} does not end on its is_unknown_*() heuristic"
        )
        assert specific == sorted(specific), f"Heuristics are not sorted: {specific}"
        assert not any(name.startswith("is_unknown_") for name in specific)


def test_is_arm_depends_on_arm_variants(fresh_caches, monkeypatch):
    """Test that is_arm() is a fallback excluded by specific ARM variants."""
    # A machine claimed by a specific variant is not generic ARM.
    monkeypatch.setattr(detection_module, "_interpreter_machine", lambda: "armv7l")
    assert is_armv7l()
    assert not is_arm()

    # An ARM machine unclaimed by any specific variant is generic ARM.
    invalidate_caches()
    monkeypatch.setattr(detection_module, "_interpreter_machine", lambda: "armv4tl")
    assert not is_armv7l()
    assert is_arm()


@pytest.mark.parametrize(
    "distro_id",
    (
        "fedora",
        "fedora-asahi-remix",
    ),
)
def test_fedora_remix_folding(monkeypatch, distro_id, fresh_caches):
    """Fedora Asahi Remix is detected as the FEDORA platform."""
    monkeypatch.setattr("extra_platforms.detection.os_release_id", lambda: distro_id)
    assert is_fedora()


def test_fedora_remix_of_another_project(monkeypatch, fresh_caches):
    """A Fedora remix released outside the Fedora Project keeps its own platform.

    Gravity Linux writes ``ID=gravity`` and ``ID_LIKE=fedora`` to its
    [`os-release` file](https://github.com/GravityLinux/packages/blob/244ea67627d8c33ea27a69189a87f34ec5b2b237/gravity-release/gravity-release.spec#L1818-L1838).
    Such a host resolves to GRAVITY: a FEDORA match beside it would make
    :func:`~extra_platforms.current_platform` raise.
    """
    mock_platform_host(monkeypatch, sys_platform="linux", os_release="gravity")

    assert current_platform() is GRAVITY


def test_arch_linux_arm_keeps_its_own_platform(monkeypatch, fresh_caches):
    """Arch Linux ARM resolves to its own platform, not to Arch Linux.

    Its [`os-release` file](https://github.com/archlinuxarm/PKGBUILDs/blob/32340242c71139a39086deba1e83d168260e8bf7/core/filesystem/os-release#L3-L4)
    sets ``ID=archarm`` and ``ID_LIKE=arch``. Such a host resolves to ARCHARM:
    an ARCH match beside it would make
    :func:`~extra_platforms.current_platform` raise.
    """
    mock_platform_host(monkeypatch, sys_platform="linux", os_release="archarm")

    assert current_platform() is ARCHARM


def test_aosc_keeps_its_own_platform(monkeypatch, fresh_caches):
    """AOSC OS resolves to its own platform, not to generic Linux.

    AOSC OS installs packages with dpkg and APT, but derives from no other
    distribution: its [`os-release` file](https://github.com/AOSC-Dev/aosc-os-abbs/blob/de9131573801db5723e1f4937123ea34e83d14c8/core-misc/aosc-aaa/autobuild/build#L81-L92)
    sets ``ID=aosc`` and no ``ID_LIKE``.
    """
    mock_platform_host(monkeypatch, sys_platform="linux", os_release="aosc")

    assert current_platform() is AOSC


@pytest.mark.parametrize(
    ("distro_id", "platform"),
    (
        # https://github.com/stanislav-tkach/os_info/blob/485b848106d81acc0c98dfcf7fafb77ad2dc6745/os_info/src/linux/tests/Alpaquita/etc/os-release#L2
        ("alpaquita", ALPAQUITA),
        # https://github.com/microsoft/azurelinux/blob/59465a636d32957f1b52e01800308bc48c563e30/SPECS/azurelinux-release/azurelinux-release.spec#L55
        ("azurelinux", AZURELINUX),
        # CBL-Mariner, the name of Azure Linux before its 3.0 release:
        # https://github.com/microsoft/azurelinux/blob/a313d25a7693f86a6322ef0790a25740b1366940/SPECS/mariner-release/mariner-release.spec#L36
        ("mariner", AZURELINUX),
        # https://github.com/ublue-os/bazzite/blob/504b9fe93af4f4001297078ac80ed3e3f99c9290/build_files/image-info.sh#L49
        ("bazzite", BAZZITE),
        # https://github.com/ublue-os/bluefin/blob/86422ce565487d6d19bfe51dc26fa0825de08d59/build_files/base/00-image-info.sh#L47
        ("bluefin", BLUEFIN),
        # https://github.com/which-distro/os-release/blob/10dfd5bc0a22e0d4da9e3a8242a2794458cf268d/elementary/7#L7
        ("elementary", ELEMENTARY),
        # https://github.com/garuda-linux/pkgbuilds/blob/6ea3456d65b3efaedaff069b2fec62abf8915ed6/garuda-hooks/garuda-hooks-runner#L12
        ("garuda", GARUDA),
        # https://github.com/instantOS/instantCLI/blob/89a1c46ff53c981801b466a4b828a841d902a116/src/arch/arch_linux_variant.rs#L359
        ("instantos", INSTANTOS),
        # https://github.com/which-distro/os-release/blob/10dfd5bc0a22e0d4da9e3a8242a2794458cf268d/neon/22.04#L6
        ("neon", KDE_NEON),
        # https://github.com/stanislav-tkach/os_info/blob/485b848106d81acc0c98dfcf7fafb77ad2dc6745/os_info/src/linux/tests/OpenCloudOS/etc/os-release#L3
        ("opencloudos", OPENCLOUDOS),
        # https://github.com/which-distro/os-release/blob/10dfd5bc0a22e0d4da9e3a8242a2794458cf268d/openEuler/24.03#L3
        ("openeuler", OPENEULER),
        # paldo publishes no source repository: `ID=paldo` is read off the
        # `/usr/lib/os-release` file of its stable live image of 2026-09-29.
        ("paldo", PALDO),
        # https://github.com/pop-os/default-settings/blob/50057964f06bda2c961bc9960af6b5c2340a810e/src/release.sh#L13
        ("pop", POP_OS),
        # https://github.com/stanislav-tkach/os_info/blob/485b848106d81acc0c98dfcf7fafb77ad2dc6745/os_info/src/linux/tests/Uos/etc/os-release#L5
        ("uos", UOS),
        # https://github.com/which-distro/os-release/blob/10dfd5bc0a22e0d4da9e3a8242a2794458cf268d/zorin/17#L6
        ("zorin", ZORIN),
    ),
)
def test_os_release_id_identifies_distribution(
    monkeypatch, distro_id, platform, fresh_caches
):
    """Each distribution resolves to its own platform from its `os-release` ID.

    The comment above each case links the source that sets the ID.
    """
    mock_platform_host(monkeypatch, sys_platform="linux", os_release=distro_id)

    assert current_platform() is platform


@pytest.mark.parametrize(
    ("distro_id", "platform"),
    (("freebsd", FREEBSD), ("hardenedbsd", HARDENEDBSD)),
)
def test_hardenedbsd_is_not_freebsd(monkeypatch, distro_id, platform, fresh_caches):
    """HardenedBSD shares FreeBSD's `sys.platform`, and its `os-release` ID differs.

    It keeps
    [`FreeBSD` as its system type](https://github.com/HardenedBSD/hardenedBSD/blob/274214796ac66326fad3c660195792765013d4af/sys/conf/newvers.sh#L52)
    and writes
    [`ID=hardenedbsd`](https://github.com/HardenedBSD/hardenedBSD/blob/274214796ac66326fad3c660195792765013d4af/libexec/rc/rc.d/os-release#L38).
    """
    mock_platform_host(monkeypatch, sys_platform="freebsd", os_release=distro_id)

    assert current_platform() is platform


@pytest.mark.parametrize(("marker", "platform"), ((False, SLACKWARE), (True, ZENWALK)))
def test_zenwalk_is_not_slackware(monkeypatch, marker, platform, fresh_caches):
    """Zenwalk keeps Slackware's `os-release` file, and adds a version file of its own.

    Both report ``ID=slackware``. Only Zenwalk carries `/etc/zenwalk-version`,
    which the postinstall script of its `zenwalk-tweaks` package writes. Values
    captured on Zenwalk 16.0 current, installed from its ISO of 2026-09-06.
    """
    mock_platform_host(monkeypatch, sys_platform="linux", os_release="slackware")
    monkeypatch.setattr(
        detection_module.Path,
        "is_file",
        # A Windows path renders its separators as backslashes.
        lambda self: marker and self.as_posix() == "/etc/zenwalk-version",
    )

    assert current_platform() is platform


@pytest.mark.parametrize(
    ("sys_platform", "platform"),
    (
        ("emscripten", EMSCRIPTEN),
        ("ios", IOS),
        # An unlisted Unix gets its lowercased `uname -s` and major release:
        # https://docs.python.org/3/library/sys.html#sys.platform
        ("redox0", REDOX),
    ),
)
def test_sys_platform_identifies_platform(
    monkeypatch, sys_platform, platform, fresh_caches
):
    """These platforms are told apart by {data}`sys.platform` alone."""
    mock_platform_host(monkeypatch, sys_platform=sys_platform)

    assert current_platform() is platform


@pytest.mark.parametrize(
    "distro_id",
    (
        "opensuse",
        "opensuse-aeon",
        "opensuse-leap",
        "opensuse-microos",
        "opensuse-slowroll",
        "opensuse-tumbleweed",
    ),
)
def test_opensuse_channel_folding(monkeypatch, distro_id, fresh_caches):
    """Any openSUSE release channel is detected as the OPENSUSE platform."""
    monkeypatch.setattr("extra_platforms.detection.os_release_id", lambda: distro_id)
    assert is_opensuse()


@pytest.mark.parametrize(
    ("distro_id", "detection_func"),
    (
        pytest.param("ol", is_oracle, id="oracle"),
        pytest.param("starfish", is_webos, id="webos"),
    ),
)
def test_raw_id_detection(fresh_caches, monkeypatch, distro_id, detection_func):
    """A platform matches the raw os-release ID of its system, not its own ID."""
    monkeypatch.setattr("extra_platforms.detection.os_release_id", lambda: distro_id)
    assert detection_func()


@pytest.mark.parametrize("machine", ("x86_64", "AMD64", "amd64", "i86pc"))
def test_x86_64_machine_aliases(fresh_caches, monkeypatch, machine):
    """Every string reported for 64-bit x86 resolves to X86_64.

    Solaris and illumos answer ``i86pc``, which names the machine family and not
    the ISA, mirroring the ``sun4u`` and ``sun4v`` aliases
    :func:`~extra_platforms.is_sparc64` already accepts. Captured on
    OpenIndiana Hipster 2026.04.
    """
    monkeypatch.setattr(detection_module, "_interpreter_machine", lambda: machine)
    monkeypatch.setattr(detection_module.platform, "machine", lambda: machine)
    assert is_x86_64()
    assert machine_architecture() is X86_64


@pytest.mark.parametrize(
    ("sys_platform", "machine", "bits", "build", "interpreter", "native"),
    (
        # Measured on an LG webOS TV: a 32-bit userland on a 64-bit kernel.
        pytest.param("linux", "aarch64", 32, None, ARMV8L, AARCH64, id="linux-arm32"),
        pytest.param("linux", "aarch64", 64, None, AARCH64, AARCH64, id="linux-arm64"),
        pytest.param("linux", "x86_64", 32, None, I686, X86_64, id="linux-x86"),
        pytest.param("linux", "armv7l", 32, None, ARMV7L, ARMV7L, id="linux-armv7l"),
        pytest.param("darwin", "arm64", 64, None, AARCH64, AARCH64, id="macos-arm64"),
        # Windows reports the native CPU, whatever the build of the interpreter.
        pytest.param("win32", "AMD64", 32, "win32", I686, X86_64, id="win-x86"),
        pytest.param("win32", "AMD64", 64, "win-amd64", X86_64, X86_64, id="win-x64"),
        pytest.param(
            "win32", "ARM64", 64, "win-amd64", X86_64, AARCH64, id="win-x64-on-arm64"
        ),
        pytest.param("win32", "ARM64", 64, "win-arm64", AARCH64, AARCH64, id="win-arm"),
    ),
)
def test_interpreter_and_machine_architectures(
    monkeypatch, fresh_caches, sys_platform, machine, bits, build, interpreter, native
):
    """The interpreter and the machine each get their own architecture."""
    monkeypatch.setattr(detection_module.sys, "platform", sys_platform)
    monkeypatch.setattr(detection_module.sys, "maxsize", 2 ** (bits - 1) - 1)
    monkeypatch.setattr(detection_module.platform, "machine", lambda: machine)
    if build:
        monkeypatch.setattr(sysconfig, "get_platform", lambda: build)
    assert current_architecture() is interpreter
    assert machine_architecture() is native
    # Both architectures describe the host, so both report its machine.
    assert interpreter.info()["machine"] == machine
    assert native.info()["machine"] == machine


@pytest.mark.parametrize(("translated", "native"), ((True, AARCH64), (False, X86_64)))
def test_rosetta_machine_architecture(monkeypatch, fresh_caches, translated, native):
    """Under Rosetta 2, macOS reports x86_64 to a process on an ARM machine."""
    monkeypatch.setattr(detection_module.sys, "platform", "darwin")
    monkeypatch.setattr(detection_module.platform, "machine", lambda: "x86_64")
    monkeypatch.setattr(detection_module, "_rosetta_translated", lambda: translated)
    assert current_architecture() is X86_64
    assert machine_architecture() is native


@unless_macos
def test_rosetta_reads_native_process():
    """macOS answers that a natively run interpreter is not translated."""
    assert not detection_module._rosetta_translated()


def test_architecture_width_follows_interpreter():
    """The architecture has the width of the interpreter, the machine at least that."""
    is_64_bit = sys.maxsize > 2**32
    assert (current_architecture() in ARCH_64_BIT) is is_64_bit
    if is_64_bit:
        assert machine_architecture() in ARCH_64_BIT


def test_unrecognized_machine_warns_once(fresh_caches, monkeypatch, caplog):
    """An unrecognized machine logs one warning, though both functions resolve it.

    The CLI calls `current_architecture()`, then `machine_architecture()`, which
    falls back to the former on such a machine.
    """
    monkeypatch.setattr(detection_module, "_interpreter_machine", lambda: "m68k")
    monkeypatch.setattr(detection_module.platform, "machine", lambda: "m68k")
    caplog.set_level(logging.WARNING)
    assert current_architecture() is UNKNOWN_ARCHITECTURE
    assert machine_architecture() is UNKNOWN_ARCHITECTURE
    assert caplog.text.count("Unrecognized architecture") == 1


PLATFORM_HOST_SIGNALS = frozenset((
    "Path",
    "environ",
    "os_release_id",
    "platform.platform",
    "platform.release",
    "platform.uname",
    "sys.platform",
))
"""Every host signal the platform detection heuristics read.

:func:`mock_platform_host` controls exactly these, and
:func:`test_platform_signals_are_all_mocked` keeps the two in step.
"""


@functools.cache
def _platform_heuristic_signals() -> frozenset[str]:
    """Collect the host signals read by every ``is_<platform>()`` heuristic.

    Walks the source of the heuristic backing each member of
    :data:`~extra_platforms.ALL_PLATFORMS`, and keeps the module-level names it
    reads: an attribute of an imported module (``sys.platform``), or an imported
    object (``os_release_id``). Names bound inside the function are skipped, and
    so are calls to sibling ``is_*()`` heuristics, which this walk covers on
    their own. Upper-case names are skipped too: they name module-level
    constants (``_CHROMEOS_IDS``), which hold fixed data and read nothing from
    the host.
    """
    heuristic_ids = {f"is_{plat.id}" for plat in ALL_PLATFORMS}
    signals = set()

    for node in ast.parse(inspect.getsource(detection_module)).body:
        if not isinstance(node, ast.FunctionDef) or node.name not in heuristic_ids:
            continue
        # Walk statements rather than the function node, to skip its decorators.
        nodes = [sub for stmt in node.body for sub in ast.walk(stmt)]

        bound = {
            sub.id
            for sub in nodes
            if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store)
        }
        bound |= {
            alias.asname or alias.name
            for sub in nodes
            if isinstance(sub, ast.ImportFrom)
            for alias in sub.names
        }

        for sub in nodes:
            if isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name):
                module_id = sub.value.id
                if module_id not in bound and inspect.ismodule(
                    getattr(detection_module, module_id, None)
                ):
                    signals.add(f"{module_id}.{sub.attr}")
            elif isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Load):
                if (
                    sub.id in bound
                    or sub.id.startswith("is_")
                    or sub.id.lstrip("_").isupper()
                ):
                    continue
                imported = getattr(detection_module, sub.id, None)
                if imported is not None and not inspect.ismodule(imported):
                    signals.add(sub.id)

    return frozenset(signals)


def test_platform_signals_are_all_mocked():
    """Every signal a platform heuristic reads is one the host mock pins.

    :func:`~extra_platforms.current_platform` evaluates all platform heuristics
    and raises as soon as two match. A signal left reading the real host
    therefore makes the result depend on where the suite runs. A heuristic
    added with a new signal fails here until :func:`mock_platform_host`
    controls that signal too.
    """
    assert _platform_heuristic_signals() == PLATFORM_HOST_SIGNALS


def mock_platform_host(
    monkeypatch,
    *,
    sys_platform: str,
    os_release: str = "",
    platform_string: str = "",
    release: str = "",
    uname: SimpleNamespace | None = None,
) -> None:
    """Make every :data:`PLATFORM_HOST_SIGNALS` entry answer for one host.

    A test asserting on :func:`~extra_platforms.current_platform` must set every
    signal, not only the ones its own heuristic reads: the resolver runs all of
    them, and a second match raises. Leaving
    :func:`~extra_platforms.platform_info.os_release_id` on the real host is what
    made ``test_illumos_excludes_solaris`` match UBUNTU next to ILLUMOS on the
    Linux runners, while it passed on the macOS and Windows ones, which carry no
    os-release file.

    Each default is the value an absent signal produces, so a caller states only
    what its simulated host reports.

    :param monkeypatch: Fixture undoing every patch at the end of the test.
    :param sys_platform: Value of :data:`sys.platform`.
    :param os_release: Distribution ID from
        :func:`~extra_platforms.platform_info.os_release_id`, empty on a host
        with no os-release file.
    :param platform_string: Return value of :func:`platform.platform`.
    :param release: Return value of :func:`platform.release`.
    :param uname: Return value of :func:`platform.uname`, defaulting to a record
        whose every field is empty.
    """
    if uname is None:
        uname = SimpleNamespace(system="", node="", release="", version="", machine="")

    monkeypatch.setattr(sys, "platform", sys_platform)
    monkeypatch.setattr(detection_module, "os_release_id", lambda: os_release)
    monkeypatch.setattr(detection_module.platform, "release", lambda: release)
    monkeypatch.setattr(detection_module.platform, "uname", lambda: uname)
    monkeypatch.setattr(
        detection_module.platform, "platform", lambda **kwargs: platform_string
    )

    # The simulated host sets no environment marker and carries no marker file.
    monkeypatch.setattr(detection_module, "environ", {})
    monkeypatch.setattr(detection_module.Path, "is_file", lambda self: False)


def test_illumos_excludes_solaris(monkeypatch, fresh_caches):
    """An illumos distribution matches ILLUMOS alone, never SOLARIS as well.

    illumos inherits the SunOS 5.11 release string from OpenSolaris, so
    :func:`platform.platform` answers ``Solaris-2.11`` there. Both heuristics
    used to match at once, which made :func:`~extra_platforms.current_platform`
    raise on every illumos host. Values captured on OpenIndiana Hipster 2026.04.
    """
    mock_platform_host(
        monkeypatch,
        sys_platform="sunos5",
        platform_string="Solaris-2.11",
        release="5.11",
        uname=SimpleNamespace(
            system="SunOS",
            node="openindiana",
            release="5.11",
            version="illumos-4648b9b8c3",
            machine="i86pc",
        ),
    )

    assert is_illumos()
    assert not is_solaris()
    assert current_platform() is ILLUMOS


def test_detection_functions_cached(fresh_caches):
    """Test that detection functions are cached with @cache decorator."""
    # Call each function twice.
    _ = is_aarch64()
    _ = is_aarch64()
    _ = is_windows()
    _ = is_windows()
    _ = is_x86_64()
    _ = is_x86_64()

    # Check that cache_info shows hits.
    assert is_aarch64.cache_info().hits >= 1
    assert is_windows.cache_info().hits >= 1
    assert is_x86_64.cache_info().hits >= 1


def test_environment_variable_ci_detection(monkeypatch, fresh_caches):
    """Test CI detection based on environment variables."""
    # Mock GitHub CI environment variable.
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    invalidate_caches()
    assert is_github_ci() is True

    # Remove GitHub CI and add GitLab CI.
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    monkeypatch.setenv("GITLAB_CI", "true")
    invalidate_caches()
    assert is_gitlab_ci() is True


def test_detection_no_circular_dependencies(fresh_caches):
    """Every detection function runs without a circular dependency."""
    # Call all trait detection functions.
    for trait in ALL_TRAITS:
        # Access the current property, which calls the detection function.
        _ = trait.current


def unset_shell_startup_vars(monkeypatch) -> None:
    """Unset the variables shells set at startup, ``PSModulePath`` included.

    ``SHELL`` and the parent process tree are then the only shell signals, so
    the shell running the suite cannot leak into the test.

    :param monkeypatch: Fixture undoing every patch at the end of the test.
    """
    for shell in ALL_SHELLS:
        assert isinstance(shell, Shell)
        if shell.version_env_var:
            monkeypatch.delenv(shell.version_env_var, raising=False)
    monkeypatch.delenv("PSModulePath", raising=False)


@pytest.mark.parametrize(
    ("shell", "executable"),
    [
        pytest.param(shell, name, id=name)
        for shell in ALL_SHELLS
        if isinstance(shell, Shell)
        for name in shell.executables
    ],
)
@pytest.mark.parametrize("source", ["SHELL", "process tree"])
def test_shell_detected_by_every_executable_name(
    monkeypatch, shell, executable, source, fresh_caches
):
    """Each file name a shell's binary goes by detects it, as its ID does."""
    path = f"/nonexistent/bin/{executable}"
    unset_shell_startup_vars(monkeypatch)
    if source == "SHELL":
        monkeypatch.setattr(_process_tree, "parent_process_tree", lambda: ())
        monkeypatch.setenv("SHELL", path)
    else:
        monkeypatch.setattr(
            _process_tree, "parent_process_tree", lambda: ((executable, path),)
        )
        monkeypatch.delenv("SHELL", raising=False)
    invalidate_caches()
    assert shell.current


def test_current_shell_prefers_a_running_pwsh_over_configured_shell(
    monkeypatch, fresh_caches
):
    """A ``pwsh`` parent process names PowerShell, whose ID is not its binary name."""
    monkeypatch.setattr(
        _process_tree,
        "parent_process_tree",
        lambda: (("pwsh", "/usr/local/bin/pwsh"),),
    )
    monkeypatch.setenv("SHELL", "/bin/zsh")
    unset_shell_startup_vars(monkeypatch)
    invalidate_caches()
    assert current_shell() is POWERSHELL


@pytest.mark.parametrize(
    ("path", "expected_id"),
    [
        ("/bin/zsh", "zsh"),
        ("/opt/homebrew/bin/pwsh", "powershell"),
        (r"C:\Program Files\PowerShell\7\pwsh.exe", "powershell"),
        ("/usr/local/bin/nu", "nushell"),
        ("/usr/local/bin/elvish", "unknown_shell"),
    ],
)
def test_shell_from_path(path, expected_id):
    """A shell path resolves to its catalog entry by name, or to the unknown shell."""
    assert shell_from_path(path).id == expected_id


@skip_windows
def test_shell_from_path_resolves_symlinks(tmp_path):
    """``sh`` linking to ``bash`` names bash: the implementation, not the interface."""
    # Link to a file under tmp_path, never the host's /bin/bash: a hermetic build
    # sandbox may have no such file, and a missing target resolves to "sh".
    target = tmp_path / "bash"
    target.touch()
    link = tmp_path / "sh"
    link.symlink_to(target)
    assert shell_from_path(link) is BASH


@skip_windows
@pytest.mark.parametrize(
    ("target", "link", "expected_id"),
    [
        # Alpine links both to BusyBox, whose sh applet is its ash.
        ("busybox", "ash", "ash"),
        ("busybox", "sh", "ash"),
        # A link to a binary going by no shell's name keeps its own name.
        ("multicall", "sh", "sh"),
    ],
)
def test_shell_from_path_resolves_multicall_binary(tmp_path, target, link, expected_id):
    """A link to a multi-call binary names the program the link name picks."""
    (tmp_path / target).touch()
    (tmp_path / link).symlink_to(tmp_path / target)
    assert shell_from_path(tmp_path / link).id == expected_id


def test_current_shell_path(monkeypatch, fresh_caches):
    """current_shell_path() prefers the running binary, then falls back to SHELL."""
    monkeypatch.setattr(detection_module, "current_shell", lambda strict=False: ZSH)

    # The process tree yields the running binary: prefer it over SHELL.
    monkeypatch.setattr(_process_tree, "nearest_path", lambda _: "/bin/zsh")
    monkeypatch.setenv("SHELL", "/bin/sh")
    invalidate_caches()
    assert current_shell_path() == "/bin/zsh"

    # No running path: fall back to the configured login shell, when it names
    # the current shell. A path that does not exist here is read as text.
    monkeypatch.setattr(_process_tree, "nearest_path", lambda _: None)
    monkeypatch.setenv("SHELL", "/nonexistent/bin/zsh")
    invalidate_caches()
    assert current_shell_path() == "/nonexistent/bin/zsh"

    # A login shell of another kind is no fallback: illumos runs the suite from
    # a bare `sh` under a bash login, and must not report bash's path for it.
    monkeypatch.setenv("SHELL", "/nonexistent/bin/bash")
    invalidate_caches()
    assert current_shell_path() is None

    # Neither source available.
    monkeypatch.delenv("SHELL", raising=False)
    invalidate_caches()
    assert current_shell_path() is None


def test_shell_info_path_ignores_another_login_shell(monkeypatch, fresh_caches):
    """``Shell.info()`` reports no path rather than the path of another shell."""
    monkeypatch.setitem(detection_module._detection_registry, "is_sh", lambda: True)
    # The running sh shows as a bare argv[0], the way illumos' ps reports it.
    monkeypatch.setattr(_process_tree, "parent_process_tree", lambda: (("sh", ""),))
    monkeypatch.setenv("SHELL", "/nonexistent/bin/bash")
    invalidate_caches()
    assert SH.info()["path"] is None

    monkeypatch.setenv("SHELL", "/nonexistent/bin/sh")
    invalidate_caches()
    assert SH.info()["path"] == "/nonexistent/bin/sh"


def test_current_shell_prefers_running_shell_over_configured_shell(
    monkeypatch, fresh_caches
):
    """A running shell (process tree) wins over a different configured ``SHELL``.

    Regression guard for the macOS Terminal.app case where the app launches a
    login fish (``-fish``) while ``$SHELL`` is still zsh (no ``chsh``): the
    running shell (fish) must win, not the configured login shell (zsh).
    """
    # The parent process tree shows fish actually running.
    monkeypatch.setattr(
        _process_tree,
        "parent_process_tree",
        lambda: (("fish", "/opt/homebrew/bin/fish"),),
    )
    # SHELL still points at the configured login shell, zsh.
    monkeypatch.setenv("SHELL", "/bin/zsh")
    # No shell-startup version variables leak into the environment.
    unset_shell_startup_vars(monkeypatch)
    invalidate_caches()
    assert current_shell() is FISH


def test_nested_ancestor_shells_all_detected(monkeypatch, fresh_caches):
    """A session shell above the running shell chain is detected in parallel.

    Regression guard for openSUSE OBS chroot builds run from a fish terminal:
    the ``/proc`` walk escapes the build root into the packager's desktop
    session, so fish sits in the ancestor tree above the bash chain running
    the build. Both shells are detected, and the primary shell stays the
    nearest running one.
    """
    monkeypatch.setattr(
        _process_tree,
        "parent_process_tree",
        lambda: (
            ("python3", "/usr/bin/python3.11"),  # pytest.
            ("bash", "/usr/bin/bash"),  # rpmbuild %check scriptlet.
            ("rpmbuild", "/usr/bin/rpmbuild"),
            ("bash", "/usr/bin/bash"),  # obs-build script.
            ("python3", "/usr/bin/python3.11"),  # osc.
            ("fish", "/usr/bin/fish"),  # Packager's desktop shell.
        ),
    )
    # `su - abuild` reset SHELL to the build user's login shell.
    monkeypatch.setenv("SHELL", "/bin/bash")
    # No shell-startup version variables leak into the environment.
    unset_shell_startup_vars(monkeypatch)
    invalidate_caches()
    assert is_bash()
    assert is_fish()
    assert current_shell() is BASH


@pytest.mark.parametrize(
    ("tree", "login_shell", "expected_id"),
    [
        # A bash script run from a zsh session.
        (
            (
                ("python3", "/usr/bin/python3"),
                ("bash", "/bin/bash"),
                ("zsh", "/bin/zsh"),
            ),
            "/bin/zsh",
            "bash",
        ),
        # Dash invoked as sh from a bash session: the /proc walk yields the
        # resolved binary and the argv[0] of the same process.
        (
            (
                ("python3", "/usr/bin/python3.14"),
                ("dash", "/usr/bin/dash"),
                ("sh", ""),
                ("bash", "/usr/bin/bash"),
            ),
            "/bin/bash",
            "dash",
        ),
        # SH stays the fallback: a zsh session running `sh -c` reports zsh.
        (
            (
                ("python3", "/usr/bin/python3"),
                ("sh", "/bin/sh"),
                ("zsh", "/bin/zsh"),
            ),
            "/bin/zsh",
            "zsh",
        ),
    ],
)
def test_current_shell_prefers_nearest_running_shell(
    monkeypatch, tree, login_shell, expected_id, fresh_caches
):
    """When shells nest, the nearest one wins over the login shell above it."""
    monkeypatch.setattr(_process_tree, "parent_process_tree", lambda: tree)
    monkeypatch.setenv("SHELL", login_shell)
    unset_shell_startup_vars(monkeypatch)
    invalidate_caches()
    assert current_shell().id == expected_id
