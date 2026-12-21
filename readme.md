<p align="center">
  <a href="https://github.com/kdeldycke/extra-platforms/">
    <img src="https://raw.githubusercontent.com/kdeldycke/extra-platforms/main/docs/assets/logo-banner.svg" alt="Extra Platforms">
  </a>
</p>

[![Last release](https://img.shields.io/pypi/v/extra-platforms.svg)](https://pypi.org/project/extra-platforms/) [![Python versions](https://img.shields.io/pypi/pyversions/extra-platforms.svg)](https://pypi.org/project/extra-platforms/) [![Downloads](https://static.pepy.tech/badge/extra-platforms/month)](https://pepy.tech/projects/extra-platforms) [![Unittests status](https://img.shields.io/github/actions/workflow/status/kdeldycke/extra-platforms/tests.yaml?branch=main&label=%F0%9F%94%AC%20Tests)](https://github.com/kdeldycke/extra-platforms/actions/workflows/tests.yaml?query=branch%3Amain) [![Documentation status](https://img.shields.io/github/actions/workflow/status/kdeldycke/extra-platforms/docs.yaml?branch=main&label=%F0%9F%93%9A%20Docs)](https://github.com/kdeldycke/extra-platforms/actions/workflows/docs.yaml?query=branch%3Amain) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.13341711.svg)](https://doi.org/10.5281/zenodo.13341711)

## What is Extra Platforms?

Extra Platforms detects the runtime architecture, operating system (including Linux distribution), shell, terminal, CI environment & AI coding agents, and exposes rich, cacheable metadata (version, codename, icon, canonical URL). It also groups them into reusable families.

- Accurate detection of architecture, OS/distribution, shell, terminal, CI systems, and AI coding agents using lightweight, cacheable heuristics.
- Rich metadata for platforms: version, codename, icon, canonical URL, and "like" relationships.
- Grouping and API primitives: predefined families, `is_*()` predicates, `current_*()` accessors, and `Group` membership helpers.
- Testing helpers: Pytest decorators and markers such as `@skip_<id>` and `@unless_<id>` for concise platform-aware tests.
- Extensible and CI-friendly: designed to be lightweight, easy to extend, and suitable for CI-aware workflows.
- Built-in Linux distribution detection via `/etc/os-release`, with no external dependencies.

## Quick start

Quickly inspect your current environment without installing anything, thanks to [`uvx`](https://docs.astral.sh/uv/guides/tools/#running-tools):

```shell-session
$ uvx extra-platforms
extra-platforms 15.1.0

── Architecture ── 📱 ARM64 (AArch64) ──[AARCH64]───────────
            id: aarch64
          (...)

── Machine architecture ── 📱 ARM64 (AArch64) ──[AARCH64]───
            id: aarch64
          (...)

── Platform ── 🍎 macOS ──[MACOS]───────────────────────────
            id: macos
          (...)

── Shell ── ℤ Zsh ──[ZSH]───────────────────────────────────
            id: zsh
          (...)

── Terminal ── 🍏 Apple Terminal ──[APPLE_TERMINAL]─────────
            id: apple_terminal
          (...)

── CI ── ❓ Unknown CI ──[UNKNOWN_CI]───────────────────────
          (...)

── Agent ── ✴️ Claude Code ──[CLAUDE_CODE]───────────────────
          (...)
```

The same output is available via `python -m extra_platforms`. Use `--json` for machine-readable output, or `--help` to see all options.

For scripting, pipe the JSON output into `jq`:

```shell-session
$ uvx extra-platforms --json | jq --raw-output .platform.id
macos
```

Or if you want to explore usage of the library in a Python REPL:

```shell-session
$ uvx --with extra-platforms python
```

```pycon
>>> import extra_platforms
>>> extra_platforms.__version__
'15.1.0'
```

## Examples

Get the current platform, from which you can access lots of metadata:

```pycon
>>> from extra_platforms import current_platform
>>> my_os = current_platform()
>>> my_os
Platform(id='macos', name='macOS')
>>> my_os.id
'macos'
>>> my_os.name
'macOS'
>>> my_os.icon
'🍎'
>>> my_os.info()
{
    'id': 'macos',
    'name': 'macOS',
    'icon': '🍎',
    'url': 'https://apple.com/macos/',
    'current': True,
    'distro_id': None,
    'release': None,
    'version': '26.2',
    'version_parts': {'major': '26', 'minor': '2', 'build_number': None},
    'like': None,
    'codename': 'Tahoe',
}
```

Check if a platform is a specific system:

```pycon
>>> from extra_platforms import is_gentoo
>>> is_gentoo()
False
```

Use groups to check if the current platform is part of a specific family:

```pycon
>>> from extra_platforms import current_platform, BSD, UNIX, LINUX
>>> current_platform()
Platform(id='macos', name='macOS')
>>> current_platform() in BSD
True
>>> current_platform() in UNIX
True
>>> current_platform() in LINUX
False
```

Or directly use the detection functions returning a boolean that is associated with each group:

```pycon
>>> from extra_platforms import is_bsd, is_unix, is_linux
>>> is_bsd()
True
>>> is_unix()
True
>>> is_linux()
False
```

List all platforms of a family:

```pycon
>>> from extra_platforms import LINUX
>>> LINUX.members
mappingproxy({
    'almalinux': Platform(id='almalinux', name='AlmaLinux'),
    'alpaquita': Platform(id='alpaquita', name='Alpaquita Linux'),
    'alpine': Platform(id='alpine', name='Alpine Linux'),
    'altlinux': Platform(id='altlinux', name='ALT Linux'),
    'amzn': Platform(id='amzn', name='Amazon Linux'),
    'android': Platform(id='android', name='Android'),
    'aosc': Platform(id='aosc', name='AOSC OS'),
    'arch': Platform(id='arch', name='Arch Linux'),
    'archarm': Platform(id='archarm', name='Arch Linux ARM'),
    'artix': Platform(id='artix', name='Artix Linux'),
    'azurelinux': Platform(id='azurelinux', name='Azure Linux'),
    'bazzite': Platform(id='bazzite', name='Bazzite'),
    'bluefin': Platform(id='bluefin', name='Bluefin'),
    'buildroot': Platform(id='buildroot', name='Buildroot'),
    'cachyos': Platform(id='cachyos', name='CachyOS'),
    'centos': Platform(id='centos', name='CentOS'),
    'chromeos': Platform(id='chromeos', name='ChromeOS'),
    'clearlinux': Platform(id='clearlinux', name='Clear Linux OS'),
    'cloudlinux': Platform(id='cloudlinux', name='CloudLinux OS'),
    'crux': Platform(id='crux', name='CRUX'),
    'debian': Platform(id='debian', name='Debian'),
    'elementary': Platform(id='elementary', name='elementary OS'),
    'endeavouros': Platform(id='endeavouros', name='EndeavourOS'),
    'exherbo': Platform(id='exherbo', name='Exherbo Linux'),
    'fedora': Platform(id='fedora', name='Fedora'),
    'garuda': Platform(id='garuda', name='Garuda Linux'),
    'generic_linux': Platform(id='generic_linux', name='Generic Linux'),
    'gentoo': Platform(id='gentoo', name='Gentoo Linux'),
    'gravity': Platform(id='gravity', name='Gravity Linux'),
    'guix': Platform(id='guix', name='Guix System'),
    'ibm_powerkvm': Platform(id='ibm_powerkvm', name='IBM PowerKVM'),
    'instantos': Platform(id='instantos', name='instantOS'),
    'kali': Platform(id='kali', name='Kali Linux'),
    'kde_neon': Platform(id='kde_neon', name='KDE neon'),
    'kvmibm': Platform(id='kvmibm', name='KVM for IBM z Systems'),
    'linuxmint': Platform(id='linuxmint', name='Linux Mint'),
    'mageia': Platform(id='mageia', name='Mageia'),
    'mandriva': Platform(id='mandriva', name='Mandriva Linux'),
    'manjaro': Platform(id='manjaro', name='Manjaro Linux'),
    'nixos': Platform(id='nixos', name='NixOS'),
    'nobara': Platform(id='nobara', name='Nobara'),
    'nutyx': Platform(id='nutyx', name='NuTyX'),
    'omarchy': Platform(id='omarchy', name='Omarchy'),
    'opencloudos': Platform(id='opencloudos', name='OpenCloudOS'),
    'openeuler': Platform(id='openeuler', name='openEuler'),
    'opensuse': Platform(id='opensuse', name='openSUSE'),
    'openwrt': Platform(id='openwrt', name='OpenWrt'),
    'oracle': Platform(id='oracle', name='Oracle Linux'),
    'paldo': Platform(id='paldo', name='paldo'),
    'parallels': Platform(id='parallels', name='Parallels'),
    'pidora': Platform(id='pidora', name='Pidora'),
    'pikaos': Platform(id='pikaos', name='PikaOS'),
    'pop_os': Platform(id='pop_os', name='Pop!_OS'),
    'raspbian': Platform(id='raspbian', name='Raspbian'),
    'rhel': Platform(id='rhel', name='RedHat Enterprise Linux'),
    'rocky': Platform(id='rocky', name='Rocky Linux'),
    'scientific': Platform(id='scientific', name='Scientific Linux'),
    'slackware': Platform(id='slackware', name='Slackware'),
    'sles': Platform(id='sles', name='SUSE Linux Enterprise Server'),
    'slitaz': Platform(id='slitaz', name='SliTaz GNU/Linux'),
    'solus': Platform(id='solus', name='Solus'),
    'sourcemage': Platform(id='sourcemage', name='Source Mage GNU/Linux'),
    'tuxedo': Platform(id='tuxedo', name='Tuxedo OS'),
    'ubuntu': Platform(id='ubuntu', name='Ubuntu'),
    'ultramarine': Platform(id='ultramarine', name='Ultramarine'),
    'uos': Platform(id='uos', name='UnionTech OS'),
    'void': Platform(id='void', name='Void Linux'),
    'webos': Platform(id='webos', name='webOS'),
    'xenserver': Platform(id='xenserver', name='XenServer'),
    'zenwalk': Platform(id='zenwalk', name='Zenwalk'),
    'zorin': Platform(id='zorin', name='Zorin OS'),
})
>>> LINUX.member_ids
frozenset({'rocky', 'kvmibm', 'pidora', 'pikaos', 'sourcemage', 'sles', 'tuxedo', 'rhel', 'opensuse', 'android', 'aosc', 'ultramarine', 'fedora', 'ubuntu', 'nixos', 'generic_linux', 'oracle', 'buildroot', 'gentoo', 'gravity', 'void', 'webos', 'chromeos', 'almalinux', 'alpine', 'slackware', 'arch', 'archarm', 'artix', 'centos', 'amzn', 'xenserver', 'nobara', 'cachyos', 'cloudlinux', 'crux', 'nutyx', 'omarchy', 'ibm_powerkvm', 'kali', 'exherbo', 'mandriva', 'openwrt', 'raspbian', 'debian', 'endeavouros', 'altlinux', 'guix', 'slitaz', 'linuxmint', 'mageia', 'scientific', 'manjaro', 'parallels', 'clearlinux', 'solus', 'alpaquita', 'azurelinux', 'bazzite', 'bluefin', 'elementary', 'garuda', 'instantos', 'kde_neon', 'opencloudos', 'openeuler', 'pop_os', 'uos', 'zorin', 'paldo', 'zenwalk'})
>>> print("\n".join([p.name for p in LINUX]))
AlmaLinux
Alpaquita Linux
Alpine Linux
ALT Linux
Amazon Linux
Android
AOSC OS
Arch Linux
Arch Linux ARM
Artix Linux
Azure Linux
Bazzite
Bluefin
Buildroot
CachyOS
CentOS
ChromeOS
Clear Linux OS
CloudLinux OS
CRUX
Debian
elementary OS
EndeavourOS
Exherbo Linux
Fedora
Garuda Linux
Generic Linux
Gentoo Linux
Gravity Linux
Guix System
IBM PowerKVM
instantOS
Kali Linux
KDE neon
KVM for IBM z Systems
Linux Mint
Mageia
Mandriva Linux
Manjaro Linux
NixOS
Nobara
NuTyX
Omarchy
OpenCloudOS
openEuler
openSUSE
OpenWrt
Oracle Linux
paldo
Parallels
Pidora
PikaOS
Pop!_OS
Raspbian
RedHat Enterprise Linux
Rocky Linux
Scientific Linux
Slackware
SUSE Linux Enterprise Server
SliTaz GNU/Linux
Solus
Source Mage GNU/Linux
Tuxedo OS
Ubuntu
Ultramarine
UnionTech OS
Void Linux
webOS
XenServer
Zenwalk
Zorin OS
```

Reduce a disparate collection of groups and platforms into a minimal descriptive set, by grouping all platforms into families:

```pycon
>>> from extra_platforms import AIX, ILLUMOS, MACOS, SOLARIS, reduce
>>> reduce([AIX, MACOS])
frozenset({
    Platform(id='macos', name='macOS'),
    Platform(id='aix', name='IBM AIX'),
})
>>> reduce([AIX, ILLUMOS, MACOS, SOLARIS])
frozenset({
    Group(id='system_v', name='AT&T System Five'),
    Platform(id='macos', name='macOS'),
})
```

## Architectures

All recognized architectures and how they're grouped:

<!-- mirror-src
from extra_platforms import ALL_ARCHITECTURES, ALL_ARCHITECTURE_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_ARCHITECTURE_GROUPS) + [ALL_ARCHITECTURES]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((🏛️ ALL_ARCHITECTURES))
        )𝘅 X86(
            (𝗶 I386)
            (𝗶 I586)
            (𝗶 I686)
            (🖥️ X86_64)
        )🌐 WEBASSEMBLY(
            (🌐 WASM32)
            (🌐 WASM64)
        )Ⅴ RISCV(
            (Ⅴ RISCV32)
            (Ⅴ RISCV64)
        )⚡ POWERPC(
            (⚡ PPC)
            (⚡ PPC64)
            (⚡ PPC64LE)
        )🐉 LOONGARCH(
            (🐉 LOONGARCH64)
        )🏢 IBM_MAINFRAME(
            (🏢 S390X)
        )☀️ ALL_SPARC(
            (☀️ SPARC)
            (☀️ SPARC64)
        )🔲 ALL_MIPS(
            (🔲 MIPS)
            (🔲 MIPS64)
            (🔲 MIPS64EL)
            (🔲 MIPSEL)
        )📱 ALL_ARM(
            (📱 AARCH64)
            (📱 ARM)
            (📱 ARMV5TEL)
            (📱 ARMV6L)
            (📱 ARMV7L)
            (📱 ARMV8L)
```

<!-- mirror-src-end -->

## Platforms

All recognized platforms and how they're grouped:

<!-- mirror-src
from extra_platforms import ALL_PLATFORMS, ALL_PLATFORM_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_PLATFORM_GROUPS) + [ALL_PLATFORMS]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((⚙️ ALL_PLATFORMS))
        )≛ UNIX_LAYERS(
            (Ͼ CYGWIN)
            (🟦 OS400)
        )𝐕 SYSTEM_V(
            (➿ AIX)
            (🔥 ILLUMOS)
            (🌞 SOLARIS)
        )🅟 OTHER_POSIX(
            (🔗 EMSCRIPTEN)
            (🍂 HAIKU)
            (🦬 HURD)
            (🧪 REDOX)
        )≚ LINUX_LAYERS(
            (⊞ WSL1)
            (⊞ WSL2)
        )🐧 LINUX(
            ( ALMALINUX)
            (🔔 ALPAQUITA)
            (🏔️ ALPINE)
            (Δ ALTLINUX)
            (⤻ AMZN)
            (🤖 ANDROID)
            ( AOSC)
            (🎗️ ARCH)
            (🦾 ARCHARM)
            (⟁ ARTIX)
            (⚓ AZURELINUX)
            (🕹️ BAZZITE)
            (🦖 BLUEFIN)
            (⛑️ BUILDROOT)
            (⌬ CACHYOS)
            (💠 CENTOS)
            (🧿 CHROMEOS)
            (✳️ CLEARLINUX)
            (꩜ CLOUDLINUX)
            (✜ CRUX)
            (🌀 DEBIAN)
            ( ELEMENTARY)
            (🚀 ENDEAVOUROS)
            (🐽 EXHERBO)
            (🎩 FEDORA)
            (🦅 GARUDA)
            (🥚 GENERIC_LINUX)
            (🗜️ GENTOO)
            (🪐 GRAVITY)
            (🐃 GUIX)
            (🤹 IBM_POWERKVM)
            (⏲️ INSTANTOS)
            (🔱 KALI)
            (💡 KDE_NEON)
            (🤹 KVMIBM)
            (🌿 LINUXMINT)
            (⍥ MAGEIA)
            (💫 MANDRIVA)
            (▲ MANJARO)
            (❄️ NIXOS)
            ( NOBARA)
            (🃏 NUTYX)
            (⧈ OMARCHY)
            (☁️ OPENCLOUDOS)
            (🦉 OPENEULER)
            (🦎 OPENSUSE)
            (📶 OPENWRT)
            (🦴 ORACLE)
            (📦 PALDO)
            (∥ PARALLELS)
            (🍓 PIDORA)
            (🐹 PIKAOS)
            (🍭 POP_OS)
            (🍓 RASPBIAN)
            (🎩 RHEL)
            (⛰️ ROCKY)
            (⚛️ SCIENTIFIC)
            (🚬 SLACKWARE)
            (🦎 SLES)
            (🕷️ SLITAZ)
            ( SOLUS)
            (🧙 SOURCEMAGE)
            (🤵 TUXEDO)
            (🎯 UBUNTU)
            (🌊 ULTRAMARINE)
            (🐲 UOS)
            (∅ VOID)
            (🌴 WEBOS)
            (Ⓧ XENSERVER)
            (🐬 ZENWALK)
            ( ZORIN)
        )Ⓑ BSD(
            (🪰 DRAGONFLY_BSD)
            (😈 FREEBSD)
            (🛡️ HARDENEDBSD)
            (📲 IOS)
            (🍎 MACOS)
            (🌘 MIDNIGHTBSD)
            (🚩 NETBSD)
            (🐡 OPENBSD)
            (🌅 SUNOS)
        )🪟 ALL_WINDOWS(
            (🪟 WINDOWS)
```

<!-- mirror-src-end -->

> [!TIP]
> More groups exist beyond those shown in the diagram, and more utilities are available for each platform. See the [platform documentation](https://kdeldycke.github.io/extra-platforms/platforms.html#groups-of-platforms) for details.

## Shells

All recognized shells:

<!-- mirror-src
from extra_platforms import ALL_SHELLS, ALL_SHELL_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_SHELL_GROUPS) + [ALL_SHELLS]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((🐚 ALL_SHELLS))
        )⌨️ WINDOWS_SHELLS(
            (▶ CMD)
            (🔷 POWERSHELL)
        )◇ OTHER_SHELLS(
            (🐟 FISH)
            (𝜈 NUSHELL)
            (🐍 XONSH)
        )🅲 C_SHELLS(
            (𝐂 CSH)
            (𝐓 TCSH)
        )💲 BOURNE_SHELLS(
            (🪶 ASH)
            (＃ BASH)
            (💨 DASH)
            (𝐊 KSH)
            (𝐒 SH)
            (ℤ ZSH)
```

<!-- mirror-src-end -->

## Terminals

All recognized terminals:

<!-- mirror-src
from extra_platforms import ALL_TERMINALS, ALL_TERMINAL_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_TERMINAL_GROUPS) + [ALL_TERMINALS]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((💻 ALL_TERMINALS))
        )⬢ WEB_TERMINALS(
            (⬡ HYPER)
            (🐈 TABBY)
            (🔵 VSCODE_TERMINAL)
        )▦ NATIVE_TERMINALS(
            (🍏 APPLE_TERMINAL)
            (𝐆 GNOME_TERMINAL)
            (⬛ ITERM2)
            (💎 KONSOLE)
            (🔀 TILIX)
            (⊡ WINDOWS_TERMINAL)
            (𝐗 XTERM)
        )⧉ MULTIPLEXERS(
            (📺 GNU_SCREEN)
            (📟 TMUX)
            (🪵 ZELLIJ)
        )🎮 GPU_TERMINALS(
            (🔳 ALACRITTY)
            (◰ CONTOUR)
            (🦶 FOOT)
            (👻 GHOSTTY)
            (🐱 KITTY)
            (🏞️ RIO)
            (🔡 WEZTERM)
```

<!-- mirror-src-end -->

## CI systems

All recognized CI systems:

<!-- mirror-src
from extra_platforms import ALL_CI, ALL_CI_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_CI_GROUPS) + [ALL_CI]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((♺ ALL_CI))
        (═ AZURE_PIPELINES)
        (⟲ BAMBOO)
        (🪁 BUILDKITE)
        (⪾ CIRCLE_CI)
        (≋ CIRRUS_CI)
        (ᚙ CODEBUILD)
        (🐙 GITHUB_CI)
        (🦊 GITLAB_CI)
        (🥫 HERMETIC_BUILD)
        (⥁ HEROKU_CI)
        (🏙️ TEAMCITY)
        (👷 TRAVIS_CI)
```

<!-- mirror-src-end -->

## Agents

All recognized AI coding agents:

<!-- mirror-src
from extra_platforms import ALL_AGENTS, ALL_AGENT_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap
print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_AGENT_GROUPS) + [ALL_AGENTS]))
-->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((🧠 ALL_AGENTS))
        (✴️ CLAUDE_CODE)
        (👾 CLINE)
        (📕 CODEX)
        (✈️ COPILOT_CLI)
        (💘 CRUSH)
        (➤ CURSOR)
        (♊ GEMINI_CLI)
        (π PI)
```

<!-- mirror-src-end -->

## Documentation

See the [full documentation](https://kdeldycke.github.io/extra-platforms/) for:

- [Installation](https://kdeldycke.github.io/extra-platforms/install.html)
- [Detection functions](https://kdeldycke.github.io/extra-platforms/detection.html)
- [CLI](https://kdeldycke.github.io/extra-platforms/cli.html)
- [Pytest decorators](https://kdeldycke.github.io/extra-platforms/pytest.html)
- [Sphinx cross-references](https://kdeldycke.github.io/extra-platforms/sphinx.html)
- [API reference](https://kdeldycke.github.io/extra-platforms/extra_platforms.html)
- [Contribution guide](https://kdeldycke.github.io/extra-platforms/contributing.html), with the commands to run the tests and build the docs

## Used in

Check these projects to get real-life examples of `extra-platforms` usage:

- ![GitHub stars](https://img.shields.io/github/stars/kdeldycke/meta-package-manager?label=%E2%AD%90&style=flat-square) [Meta Package Manager](https://github.com/kdeldycke/meta-package-manager) - A unifying CLI for multiple package managers.
- ![GitHub stars](https://img.shields.io/github/stars/kdeldycke/mail-deduplicate?label=%E2%AD%90&style=flat-square) [Mail Deduplicate](https://github.com/kdeldycke/mail-deduplicate) - Deduplicate emails in mail files and folders.
- ![GitHub stars](https://img.shields.io/github/stars/kdeldycke/click-extra?label=%E2%AD%90&style=flat-square) [Click Extra](https://github.com/kdeldycke/click-extra) - Drop-in replacement for Click to make user-friendly and colorful CLI.

[Open an issue](https://github.com/kdeldycke/extra-platforms/issues/new) to add your project to this list if you rely on Extra Platforms.
