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
"""Platform definitions and metadata.

```{important}
Not every distribution gets a dedicated entry. The granularity policy is:

- Independent derivative distributions each get their own platform, even when
  they build on a parent distribution. Ubuntu, Kali Linux, Linux Mint, Raspbian
  and PikaOS are all Debian derivatives, but each is managed by its own
  organization, with its own identity, release cadence and package
  repositories.
- Release channels, variants and flavors of a single distribution, managed by
  the same organization as the parent, are folded into the parent's platform.
  Every openSUSE channel (Tumbleweed, Leap, Slowroll, MicroOS, ...) is
  detected as {data}`~extra_platforms.OPENSUSE` by its ``is_opensuse()``
  detection function, and Fedora Asahi Remix is detected as
  {data}`~extra_platforms.FEDORA` by its ``is_fedora()`` function, while the
  raw channel ID remains available through ``Platform.info()``.
```

```{note}
Default icons are inspired from Starship project:
- https://starship.rs/config/#os
- https://github.com/starship/starship/blob/master/.github/config-schema.json

Some icons, especially Linux distributions, have their own dedicated [codepoints in NerdFonts](https://www.nerdfonts.com/cheat-sheet).
```
"""

from __future__ import annotations

from .trait import Platform

AIX = Platform("aix", "IBM AIX", "➿", "https://ibm.com/products/aix/")

ALMALINUX = Platform("almalinux", "AlmaLinux", "", "https://almalinux.org")
"""
```{note}
AlmaLinux has no representative Unicode emoji, so like
{data}`~extra_platforms.NOBARA` it uses a [NerdFont](https://www.nerdfonts.com)
icon instead:
[`` (`nf-linux-almalinux`,
`f31d`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-almalinux).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```
"""

ALPAQUITA = Platform(
    "alpaquita", "Alpaquita Linux", "🔔", "https://bell-sw.com/alpaquita-linux/"
)

ALPINE = Platform("alpine", "Alpine Linux", "🏔️", "https://alpinelinux.org")

ALTLINUX = Platform("altlinux", "ALT Linux", "Δ", "https://altlinux.org")

AMZN = Platform("amzn", "Amazon Linux", "⤻", "https://aws.amazon.com/amazon-linux-ami/")

ANDROID = Platform("android", "Android", "🤖", "https://android.com")

AOSC = Platform("aosc", "AOSC OS", "", "https://aosc.io")
"""
```{note}
AOSC OS has no representative Unicode emoji, and the 🐱 that Starship gives it is
already taken by {data}`~extra_platforms.KITTY`. So like
{data}`~extra_platforms.ALMALINUX` it uses a [NerdFont](https://www.nerdfonts.com)
icon instead:
[`` (`nf-linux-aosc`,
`f301`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-aosc).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```
"""

ARCH = Platform("arch", "Arch Linux", "🎗️", "https://archlinux.org")

ARCHARM = Platform("archarm", "Arch Linux ARM", "🦾", "https://archlinuxarm.org")
"""
```{note}
The ribbon of {data}`~extra_platforms.ARCH` stays with Arch Linux, so this
platform takes a mechanical arm, for ARM.
```
"""

ARTIX = Platform("artix", "Artix Linux", "⟁", "https://artixlinux.org")

AZURELINUX = Platform(
    "azurelinux", "Azure Linux", "⚓", "https://github.com/microsoft/azurelinux"
)
"""
```{note}
The 🌊 that Starship gives this distribution is already taken by
{data}`~extra_platforms.ULTRAMARINE`, so this platform takes an anchor, for
Mariner, its name until its 3.0 release.
```
"""

BAZZITE = Platform("bazzite", "Bazzite", "🕹️", "https://bazzite.gg")
"""
```{note}
The 🎮 that Starship gives Bazzite is already taken by
{data}`~extra_platforms.GPU_TERMINALS`, so this platform takes a joystick,
for its focus on gaming.
```
"""

BLUEFIN = Platform("bluefin", "Bluefin", "🦖", "https://projectbluefin.io")
"""
```{note}
The 🐟 that Starship gives Bluefin is already taken by
{data}`~extra_platforms.FISH`, so this platform takes a dinosaur, after the
*Deinonychus* mascot of the project.
```
"""

BUILDROOT = Platform("buildroot", "Buildroot", "⛑️", "https://buildroot.org")

CACHYOS = Platform("cachyos", "CachyOS", "⌬", "https://cachyos.org")

CENTOS = Platform("centos", "CentOS", "💠", "https://centos.org")

CHROMEOS = Platform("chromeos", "ChromeOS", "🧿", "https://chromeos.google")

CLEARLINUX = Platform(
    "clearlinux", "Clear Linux OS", "✳️", "https://github.com/clearlinux"
)

CLOUDLINUX = Platform("cloudlinux", "CloudLinux OS", "꩜", "https://cloudlinux.com")

CRUX = Platform("crux", "CRUX", "✜", "https://crux.nu")

CYGWIN = Platform("cygwin", "Cygwin", "Ͼ", "https://cygwin.com")

DEBIAN = Platform("debian", "Debian", "🌀", "https://debian.org")

DRAGONFLY_BSD = Platform(
    "dragonfly_bsd", "DragonFly BSD", "🪰", "https://www.dragonflybsd.org"
)

ELEMENTARY = Platform("elementary", "elementary OS", "", "https://elementary.io")
"""
```{note}
elementary OS has no representative Unicode emoji, and the 🍏 that
Starship gives it is already taken by {data}`~extra_platforms.APPLE_TERMINAL`. So like
{data}`~extra_platforms.ALMALINUX` it uses a [NerdFont](https://www.nerdfonts.com)
icon instead:
[`` (`nf-linux-elementary`,
`f309`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-elementary).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```
"""

EMSCRIPTEN = Platform("emscripten", "Emscripten", "🔗", "https://emscripten.org")

ENDEAVOUROS = Platform("endeavouros", "EndeavourOS", "🚀", "https://endeavouros.com")

EXHERBO = Platform("exherbo", "Exherbo Linux", "🐽", "https://exherbolinux.org")

FEDORA = Platform("fedora", "Fedora", "🎩", "https://fedoraproject.org")

FREEBSD = Platform("freebsd", "FreeBSD", "😈", "https://freebsd.org")

GARUDA = Platform("garuda", "Garuda Linux", "🦅", "https://garudalinux.org")

GENERIC_LINUX = Platform("generic_linux", "Generic Linux", "🥚", "https://kernel.org")

GENTOO = Platform("gentoo", "Gentoo Linux", "🗜️", "https://gentoo.org")

GRAVITY = Platform("gravity", "Gravity Linux", "🪐", "https://gravitylinux.org")
"""
```{note}
The Gravity Linux logo is an apple, the icon {data}`~extra_platforms.MACOS`
already uses, so this platform takes a planet for gravity instead.
```
"""

GUIX = Platform("guix", "Guix System", "🐃", "https://guix.gnu.org")

HAIKU = Platform("haiku", "Haiku", "🍂", "https://www.haiku-os.org")

HARDENEDBSD = Platform("hardenedbsd", "HardenedBSD", "🛡️", "https://hardenedbsd.org")

HURD = Platform("hurd", "GNU/Hurd", "🦬", "https://www.gnu.org/software/hurd/")

IBM_POWERKVM = Platform(
    "ibm_powerkvm",
    "IBM PowerKVM",
    "🤹",
    "https://ibm.com/mysupport/s/topic/0TO50000000QkyPGAS/",
)

ILLUMOS = Platform("illumos", "illumos", "🔥", "https://illumos.org")

INSTANTOS = Platform("instantos", "instantOS", "⏲️", "https://instantos.io")

IOS = Platform("ios", "iOS", "📲", "https://www.apple.com/os/ios/")
"""
```{note}
The 📱 that Starship gives iOS is already taken by the ARM
architectures, like {data}`~extra_platforms.AARCH64`, so this platform takes
a phone with an arrow.
```
"""

KALI = Platform("kali", "Kali Linux", "🔱", "https://kali.org")

KDE_NEON = Platform("kde_neon", "KDE neon", "💡", "https://neon.kde.org")
"""
```{note}
The ⚛️ that Starship gives KDE neon is already taken by
{data}`~extra_platforms.SCIENTIFIC`, so this platform takes a light bulb, for
neon.
```
"""

KVMIBM = Platform(
    "kvmibm", "KVM for IBM z Systems", "🤹", "https://ibm.com/products/kvm/"
)

LINUXMINT = Platform("linuxmint", "Linux Mint", "🌿", "https://linuxmint.com")

MACOS = Platform("macos", "macOS", "🍎", "https://apple.com/macos/")

MAGEIA = Platform("mageia", "Mageia", "⍥", "https://mageia.org")

MANDRIVA = Platform(
    "mandriva",
    "Mandriva Linux",
    "💫",
    "https://web.archive.org/web/20150522203942/https://mandriva.com/en/mbs/",
)

MANJARO = Platform("manjaro", "Manjaro Linux", "▲", "https://manjaro.org")

MIDNIGHTBSD = Platform("midnightbsd", "MidnightBSD", "🌘", "https://midnightbsd.org")

NETBSD = Platform("netbsd", "NetBSD", "🚩", "https://netbsd.org")

NIXOS = Platform("nixos", "NixOS", "❄️", "https://nixos.org")

NOBARA = Platform("nobara", "Nobara", "", "https://nobaraproject.org")
"""
```{note}
Instead of using a loose Unicode icon for the Nobara OS, or just not adding any, we
are using a [NerdFont](https://www.nerdfonts.com) icon instead:
[`` (`nf-linux-nobara`,
`f380`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-nobara).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```

```{todo}
In the future, we may want to have two icons for each platform, one that is
Unicode-based, the other that is NerdFont-based.
```
"""

NUTYX = Platform("nutyx", "NuTyX", "🃏", "https://nutyx.org")

OMARCHY = Platform("omarchy", "Omarchy", "⧈", "https://omarchy.org")

OPENBSD = Platform("openbsd", "OpenBSD", "🐡", "https://openbsd.org")

OPENCLOUDOS = Platform("opencloudos", "OpenCloudOS", "☁️", "https://opencloudos.org")

OPENEULER = Platform("openeuler", "openEuler", "🦉", "https://www.openeuler.org/en/")

OPENSUSE = Platform("opensuse", "openSUSE", "🦎", "https://opensuse.org")

OPENWRT = Platform("openwrt", "OpenWrt", "📶", "https://openwrt.org")

ORACLE = Platform("oracle", "Oracle Linux", "🦴", "https://oracle.com/linux/")

OS400 = Platform("os400", "IBM i", "🟦", "https://en.wikipedia.org/wiki/IBM_i")

PALDO = Platform("paldo", "paldo", "📦", "https://www.paldo.org")
"""
```{note}
The paldo logo shows Tux in front of a stack of cardboard boxes, hence the 📦.
```
"""

PARALLELS = Platform("parallels", "Parallels", "∥", "https://parallels.com")

PIDORA = Platform(
    "pidora",
    "Pidora",
    "🍓",
    "https://web.archive.org/web/20200227132047/http://pidora.ca:80/",
)

PIKAOS = Platform("pikaos", "PikaOS", "🐹", "https://pika-os.com")

POP_OS = Platform("pop_os", "Pop!_OS", "🍭", "https://system76.com/pop/")

RASPBIAN = Platform("raspbian", "Raspbian", "🍓", "https://raspberrypi.com/software/")

REDOX = Platform("redox", "Redox OS", "🧪", "https://www.redox-os.org")

RHEL = Platform("rhel", "RedHat Enterprise Linux", "🎩", "https://redhat.com/rhel/")

ROCKY = Platform("rocky", "Rocky Linux", "⛰️", "https://rockylinux.org")

SCIENTIFIC = Platform(
    "scientific", "Scientific Linux", "⚛️", "https://scientificlinux.org"
)

SLACKWARE = Platform("slackware", "Slackware", "🚬", "https://www.slackware.com")

SLES = Platform(
    "sles", "SUSE Linux Enterprise Server", "🦎", "https://suse.com/products/server/"
)

SLITAZ = Platform("slitaz", "SliTaz GNU/Linux", "🕷️", "https://slitaz.org")

SOLARIS = Platform("solaris", "Solaris", "🌞", "https://oracle.com/solaris")

SOLUS = Platform("solus", "Solus", "", "https://getsol.us")
"""
```{note}
Solus has no representative Unicode emoji, and the 🌞 that would evoke its name is
already taken by {data}`~extra_platforms.SOLARIS`. So like
{data}`~extra_platforms.ALMALINUX` it uses a [NerdFont](https://www.nerdfonts.com)
icon instead:
[`` (`nf-linux-solus`,
`f32d`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-solus).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```
"""

SOURCEMAGE = Platform(
    "sourcemage", "Source Mage GNU/Linux", "🧙", "https://sourcemage.org"
)

SUNOS = Platform("sunos", "SunOS", "🌅", "https://wikipedia.org/wiki/SunOS")

TUXEDO = Platform("tuxedo", "Tuxedo OS", "🤵", "https://tuxedocomputers.com/os")

UBUNTU = Platform("ubuntu", "Ubuntu", "🎯", "https://ubuntu.com")

ULTRAMARINE = Platform(
    "ultramarine", "Ultramarine", "🌊", "https://ultramarine-linux.org"
)

UNKNOWN_PLATFORM = Platform(
    "unknown_platform",
    "Unknown platform",
    "❓",
    "https://en.wikipedia.org/wiki/Computer_platform",
)

UOS = Platform("uos", "UnionTech OS", "🐲", "https://www.uniontech.com")

VOID = Platform("void", "Void Linux", "∅", "https://voidlinux.org/")

WEBOS = Platform("webos", "webOS", "🌴", "https://webostv.developer.lge.com")

WINDOWS = Platform("windows", "Windows", "🪟", "https://windows.com")

WSL1 = Platform(
    "wsl1",
    "Windows Subsystem for Linux v1",
    "⊞",
    "https://learn.microsoft.com/windows/wsl",
)

WSL2 = Platform(
    "wsl2",
    "Windows Subsystem for Linux v2",
    "⊞",
    "https://learn.microsoft.com/windows/wsl",
)

XENSERVER = Platform("xenserver", "XenServer", "Ⓧ", "https://xenproject.org")

ZENWALK = Platform("zenwalk", "Zenwalk", "🐬", "https://www.zenwalk.org")
"""
```{note}
The Zenwalk logo is a dolphin, which its `Zen` icon theme ships as `zenwalk.svg`.
```
"""

ZORIN = Platform("zorin", "Zorin OS", "", "https://zorin.com/os/")
"""
```{note}
Zorin OS has no representative Unicode emoji, and the 🔹 that
Starship gives it is a geometric shape, which this library keeps for groups. So like
{data}`~extra_platforms.ALMALINUX` it uses a [NerdFont](https://www.nerdfonts.com)
icon instead:
[`` (`nf-linux-zorin`,
`f32f`)](https://www.nerdfonts.com/cheat-sheet?glyphSearch=nf-linux-zorin).

The side-effect of using a NerdFont character is it will only display correctly
when using a supported font. Otherwise, it will appear as an unknown or invisible
character depending on the fonts.
```
"""
