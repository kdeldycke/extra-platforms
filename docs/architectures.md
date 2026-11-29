# {octicon}`cpu` Architectures

```{py:currentmodule} extra_platforms
```

Each architecture represents a CPU instruction set, and is associated with:

- a unique architecture ID
- a human-readable name
- an icon (emoji / unicode character)
- a [detection function](detection.md)
- various metadata in its `info()` method

## Architecture usage

Each architecture is materialized by an {class}`~Architecture` object, from which you can access various metadata:

```pycon
>>> from extra_platforms import X86_64
>>> X86_64
Architecture(id='x86_64', name='x86-64 (AMD64)')
>>> X86_64.id
'x86_64'
>>> X86_64.current
True
>>> X86_64.info()
{'id': 'x86_64', 'name': 'x86-64 (AMD64)', 'icon': '🖥️', 'url': 'https://en.wikipedia.org/wiki/X86-64', 'current': True, 'machine': 'x86_64', 'processor': None}
```

To check if the current architecture matches a specific architecture, use the corresponding [detection function](detection.md):

```pycon
>>> from extra_platforms import is_x86_64
>>> is_x86_64()
True
```

The current architecture can be obtained via the `current_architecture()` function:

```pycon
>>> from extra_platforms import current_architecture
>>> current_architecture()
Architecture(id='x86_64', name='x86-64 (AMD64)')
```

## Exactly one architecture matches

Architecture detection follows the Python interpreter. It reads {func}`platform.machine`, the machine name the operating system reports to the interpreter, and corrects it where the interpreter runs as another machine: see [Interpreter and machine](#interpreter-and-machine). Detection functions normalize the spelling differences between systems, so `aarch64` (Linux), `arm64` (macOS) and `ARM64` (Windows) all resolve to {data}`~AARCH64`, and the `AMD64` reported by Windows resolves to {data}`~X86_64`.

Some systems report a machine family instead of the instruction set. Solaris and illumos answer `i86pc` on 64-bit x86, which resolves to {data}`~X86_64`. On SPARC they answer `sun4u` or `sun4v`, which both resolve to {data}`~SPARC64`.

Under a translation layer like Rosetta 2 or qemu user-mode emulation, {func}`platform.machine` itself reports the emulated architecture, not the CPU underneath, and {func}`~current_architecture` follows it. Under qemu, {func}`~machine_architecture` does too. Under Rosetta 2, it asks macOS whether the process is translated, and returns {data}`~AARCH64`.

Unlike [shells](shells.md), architectures are mutually exclusive: at most one detection function returns `True` at any time. {func}`~is_arm` preserves that property while acting as a fallback: it only matches ARM machines not covered by the more precise {data}`~ARMV5TEL`, {data}`~ARMV6L`, {data}`~ARMV7L`, {data}`~ARMV8L` and {data}`~AARCH64` variants. {func}`~current_architecture` treats several simultaneous matches as a bug and raises `RuntimeError`.

## Interpreter and machine

{func}`~current_architecture` returns the architecture the Python interpreter runs as, and every detection function, group and `pytest` decorator follows it. {func}`~machine_architecture` returns the architecture of the machine, as the operating system reports it. The two differ only for an interpreter that is narrower than its 64-bit ARM or x86 machine, or emulated by it:

| Interpreter                      | {func}`platform.machine` | {func}`~current_architecture` | {func}`~machine_architecture` |
| :------------------------------- | :----------------------- | :---------------------------- | :---------------------------- |
| 32-bit Python, 64-bit ARM kernel | `aarch64`                | {data}`~ARMV8L`               | {data}`~AARCH64`              |
| 32-bit Python, 64-bit x86 kernel | `x86_64`                 | {data}`~I686`                 | {data}`~X86_64`               |
| 32-bit Python, 64-bit Windows    | `AMD64`                  | {data}`~I686`                 | {data}`~X86_64`               |
| x64 Python, Windows for ARM      | `ARM64`                  | {data}`~X86_64`               | {data}`~AARCH64`              |
| x86_64 Python, Rosetta 2         | `x86_64`                 | {data}`~X86_64`               | {data}`~AARCH64`              |

A 32-bit interpreter on a 64-bit kernel gets the name that the kernel itself gives a 32-bit process under the `linux32` personality: `armv8l` or `i686`. On Windows, {func}`platform.machine` reads the CPU, so the platform the interpreter was built for, from {func}`sysconfig.get_platform`, names the machine of the interpreter.

LG's webOS TVs run a 32-bit userland on a 64-bit kernel:

```pycon
>>> from extra_platforms import current_architecture, machine_architecture
>>> current_architecture()
Architecture(id='armv8l', name='ARMv8 (32-bit, little-endian)')
>>> machine_architecture()
Architecture(id='aarch64', name='ARM64 (AArch64)')
```

## Recognized architectures

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES
from extra_platforms._docs import generate_trait_table

print(generate_trait_table(ALL_ARCHITECTURES))
```

<!-- mirror -->

| Icon | Symbol               | Name                           | Detection function      |
| :--: | :------------------- | :----------------------------- | :---------------------- |
|  📱  | {data}`~AARCH64`     | ARM64 (AArch64)                | {func}`~is_aarch64`     |
|  📱  | {data}`~ARM`         | ARM (32-bit)                   | {func}`~is_arm`         |
|  📱  | {data}`~ARMV5TEL`    | ARMv5TE (little-endian)        | {func}`~is_armv5tel`    |
|  📱  | {data}`~ARMV6L`      | ARMv6 (little-endian)          | {func}`~is_armv6l`      |
|  📱  | {data}`~ARMV7L`      | ARMv7 (little-endian)          | {func}`~is_armv7l`      |
|  📱  | {data}`~ARMV8L`      | ARMv8 (32-bit, little-endian)  | {func}`~is_armv8l`      |
|  𝗶   | {data}`~I386`        | Intel 80386 (i386)             | {func}`~is_i386`        |
|  𝗶   | {data}`~I586`        | Intel Pentium (i586)           | {func}`~is_i586`        |
|  𝗶   | {data}`~I686`        | Intel Pentium Pro (i686)       | {func}`~is_i686`        |
|  🐉  | {data}`~LOONGARCH64` | LoongArch (64-bit)             | {func}`~is_loongarch64` |
|  🔲  | {data}`~MIPS`        | MIPS (32-bit, big-endian)      | {func}`~is_mips`        |
|  🔲  | {data}`~MIPS64`      | MIPS64 (big-endian)            | {func}`~is_mips64`      |
|  🔲  | {data}`~MIPS64EL`    | MIPS64 (little-endian)         | {func}`~is_mips64el`    |
|  🔲  | {data}`~MIPSEL`      | MIPS (32-bit, little-endian)   | {func}`~is_mipsel`      |
|  ⚡  | {data}`~PPC`         | PowerPC (32-bit)               | {func}`~is_ppc`         |
|  ⚡  | {data}`~PPC64`       | PowerPC 64-bit (big-endian)    | {func}`~is_ppc64`       |
|  ⚡  | {data}`~PPC64LE`     | PowerPC 64-bit (little-endian) | {func}`~is_ppc64le`     |
|  Ⅴ   | {data}`~RISCV32`     | RISC-V (32-bit)                | {func}`~is_riscv32`     |
|  Ⅴ   | {data}`~RISCV64`     | RISC-V (64-bit)                | {func}`~is_riscv64`     |
|  🏢  | {data}`~S390X`       | IBM z/Architecture (s390x)     | {func}`~is_s390x`       |
|  ☀️  | {data}`~SPARC`       | SPARC (32-bit)                 | {func}`~is_sparc`       |
|  ☀️  | {data}`~SPARC64`     | SPARC (64-bit)                 | {func}`~is_sparc64`     |
|  🌐  | {data}`~WASM32`      | WebAssembly (32-bit)           | {func}`~is_wasm32`      |
|  🌐  | {data}`~WASM64`      | WebAssembly (64-bit)           | {func}`~is_wasm64`      |
|  🖥️  | {data}`~X86_64`      | x86-64 (AMD64)                 | {func}`~is_x86_64`      |

```{hint}
The {data}`~UNKNOWN_ARCHITECTURE` trait represents an unrecognized
architecture. It is not included in the {data}`~ALL_ARCHITECTURES` group,
and will be returned by {func}`~current_architecture` if the current
architecture is not recognized.
```

<!-- mirror-end -->

## Groups of architectures

### All architecture groups

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURE_GROUPS
from extra_platforms._docs import generate_group_table

print(generate_group_table(ALL_ARCHITECTURE_GROUPS))
```

<!-- mirror -->

| Icon | Symbol                     | Description                 | [Detection](detection.md)    | {attr}`Canonical <Group.canonical>` |
| :--: | :------------------------- | :-------------------------- | :--------------------------- | :---------------------------------: |
|  🏛️  | {data}`~ALL_ARCHITECTURES` | All architectures           | {func}`~is_any_architecture` |                                     |
|  📱  | {data}`~ALL_ARM`           | ARM architectures           | {func}`~is_any_arm`          |                  ⬥                  |
|  🔲  | {data}`~ALL_MIPS`          | MIPS architectures          | {func}`~is_any_mips`         |                  ⬥                  |
|  ☀️  | {data}`~ALL_SPARC`         | SPARC architectures         | {func}`~is_any_sparc`        |                  ⬥                  |
|  ³²  | {data}`~ARCH_32_BIT`       | 32-bit architectures        | {func}`~is_arch_32_bit`      |                                     |
|  ⁶⁴  | {data}`~ARCH_64_BIT`       | 64-bit architectures        | {func}`~is_arch_64_bit`      |                                     |
|  ⬆️  | {data}`~BIG_ENDIAN`        | Big-endian architectures    | {func}`~is_big_endian`       |                                     |
|  🏢  | {data}`~IBM_MAINFRAME`     | IBM mainframe               | {func}`~is_ibm_mainframe`    |                  ⬥                  |
|  ⬇️  | {data}`~LITTLE_ENDIAN`     | Little-endian architectures | {func}`~is_little_endian`    |                                     |
|  🐉  | {data}`~LOONGARCH`         | LoongArch                   | {func}`~is_loongarch`        |                  ⬥                  |
|  ⚡  | {data}`~POWERPC`           | PowerPC family              | {func}`~is_powerpc`          |                  ⬥                  |
|  Ⅴ   | {data}`~RISCV`             | RISC-V family               | {func}`~is_riscv`            |                  ⬥                  |
|  🌐  | {data}`~WEBASSEMBLY`       | WebAssembly                 | {func}`~is_webassembly`      |                  ⬥                  |
|  𝘅   | {data}`~X86`               | x86 family                  | {func}`~is_x86`              |                  ⬥                  |

```{hint}
Canonical groups are non-overlapping groups that together cover all
recognized traits. They are marked with a ⬥ icon in the table above.

Other groups are provided for convenience, but overlap with each other or
with canonical groups.
```

<!-- mirror-end -->

### Canonical groups

All recognized architectures are grouped in canonical families, with each architecture belonging to exactly one family.

Here are the non-overlapping families that encompass all recognized architectures, visualized as a Sankey diagram:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, ALL_ARCHITECTURE_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_sankey

print(generate_sankey(list(CANONICAL_GROUPS & ALL_ARCHITECTURE_GROUPS) + [ALL_ARCHITECTURES]))
```

<!-- mirror -->

```mermaid
---
config: {"sankey": {"showValues": false, "width": 800, "height": 800}}
---
sankey-beta

ALL_ARCHITECTURES,ALL_ARM,6
ALL_ARCHITECTURES,X86,4
ALL_ARCHITECTURES,ALL_MIPS,4
ALL_ARCHITECTURES,POWERPC,3
ALL_ARCHITECTURES,WEBASSEMBLY,2
ALL_ARCHITECTURES,RISCV,2
ALL_ARCHITECTURES,ALL_SPARC,2
ALL_ARCHITECTURES,LOONGARCH,1
ALL_ARCHITECTURES,IBM_MAINFRAME,1
ALL_ARM,AARCH64,1
ALL_ARM,ARM,1
ALL_ARM,ARMV5TEL,1
ALL_ARM,ARMV6L,1
ALL_ARM,ARMV7L,1
ALL_ARM,ARMV8L,1
X86,I386,1
X86,I586,1
X86,I686,1
X86,X86_64,1
ALL_MIPS,MIPS,1
ALL_MIPS,MIPS64,1
ALL_MIPS,MIPS64EL,1
ALL_MIPS,MIPSEL,1
POWERPC,PPC,1
POWERPC,PPC64,1
POWERPC,PPC64LE,1
WEBASSEMBLY,WASM32,1
WEBASSEMBLY,WASM64,1
RISCV,RISCV32,1
RISCV,RISCV64,1
ALL_SPARC,SPARC,1
ALL_SPARC,SPARC64,1
LOONGARCH,LOONGARCH64,1
IBM_MAINFRAME,S390X,1
```

<!-- mirror-end -->

```{todo}
Label the nodes of every Sankey diagram in this documentation with their icons, once the Mermaid Sankey parser accepts non-ASCII characters, as tracked in [`mermaid-js/mermaid#6822`](https://github.com/mermaid-js/mermaid/issues/6822).
```

And the same families visualized as a mindmap:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, ALL_ARCHITECTURE_GROUPS, CANONICAL_GROUPS
from extra_platforms._docs import generate_traits_mindmap

print(generate_traits_mindmap(list(CANONICAL_GROUPS & ALL_ARCHITECTURE_GROUPS) + [ALL_ARCHITECTURES]))
```

<!-- mirror -->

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

<!-- mirror-end -->

### Bitness groups

Architectures are also grouped by bitness (32-bit vs 64-bit), visualized as a Sankey diagram:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, ARCH_32_BIT, ARCH_64_BIT
from extra_platforms._docs import generate_sankey

print(generate_sankey([ARCH_32_BIT, ARCH_64_BIT, ALL_ARCHITECTURES]))
```

<!-- mirror -->

```mermaid
---
config: {"sankey": {"showValues": false, "width": 800, "height": 800}}
---
sankey-beta

ALL_ARCHITECTURES,ARCH_32_BIT,14
ALL_ARCHITECTURES,ARCH_64_BIT,11
ARCH_32_BIT,ARM,1
ARCH_32_BIT,ARMV5TEL,1
ARCH_32_BIT,ARMV6L,1
ARCH_32_BIT,ARMV7L,1
ARCH_32_BIT,ARMV8L,1
ARCH_32_BIT,I386,1
ARCH_32_BIT,I586,1
ARCH_32_BIT,I686,1
ARCH_32_BIT,MIPS,1
ARCH_32_BIT,MIPSEL,1
ARCH_32_BIT,PPC,1
ARCH_32_BIT,RISCV32,1
ARCH_32_BIT,SPARC,1
ARCH_32_BIT,WASM32,1
ARCH_64_BIT,AARCH64,1
ARCH_64_BIT,LOONGARCH64,1
ARCH_64_BIT,MIPS64,1
ARCH_64_BIT,MIPS64EL,1
ARCH_64_BIT,PPC64,1
ARCH_64_BIT,PPC64LE,1
ARCH_64_BIT,RISCV64,1
ARCH_64_BIT,S390X,1
ARCH_64_BIT,SPARC64,1
ARCH_64_BIT,WASM64,1
ARCH_64_BIT,X86_64,1
```

<!-- mirror-end -->

And the same bitness groups visualized as a mindmap:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, ARCH_32_BIT, ARCH_64_BIT
from extra_platforms._docs import generate_traits_mindmap

print(generate_traits_mindmap([ARCH_32_BIT, ARCH_64_BIT, ALL_ARCHITECTURES]))
```

<!-- mirror -->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((🏛️ ALL_ARCHITECTURES))
        )⁶⁴ ARCH_64_BIT(
            (📱 AARCH64)
            (🐉 LOONGARCH64)
            (🔲 MIPS64)
            (🔲 MIPS64EL)
            (⚡ PPC64)
            (⚡ PPC64LE)
            (Ⅴ RISCV64)
            (🏢 S390X)
            (☀️ SPARC64)
            (🌐 WASM64)
            (🖥️ X86_64)
        )³² ARCH_32_BIT(
            (📱 ARM)
            (📱 ARMV5TEL)
            (📱 ARMV6L)
            (📱 ARMV7L)
            (📱 ARMV8L)
            (𝗶 I386)
            (𝗶 I586)
            (𝗶 I686)
            (🔲 MIPS)
            (🔲 MIPSEL)
            (⚡ PPC)
            (Ⅴ RISCV32)
            (☀️ SPARC)
            (🌐 WASM32)
```

<!-- mirror-end -->

### Endianness groups

Architectures are also grouped by endianness (big-endian vs little-endian), visualized as a Sankey diagram:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, BIG_ENDIAN, LITTLE_ENDIAN
from extra_platforms._docs import generate_sankey

print(generate_sankey([BIG_ENDIAN, LITTLE_ENDIAN, ALL_ARCHITECTURES]))
```

<!-- mirror -->

```mermaid
---
config: {"sankey": {"showValues": false, "width": 800, "height": 800}}
---
sankey-beta

ALL_ARCHITECTURES,LITTLE_ENDIAN,18
ALL_ARCHITECTURES,BIG_ENDIAN,7
LITTLE_ENDIAN,AARCH64,1
LITTLE_ENDIAN,ARM,1
LITTLE_ENDIAN,ARMV5TEL,1
LITTLE_ENDIAN,ARMV6L,1
LITTLE_ENDIAN,ARMV7L,1
LITTLE_ENDIAN,ARMV8L,1
LITTLE_ENDIAN,I386,1
LITTLE_ENDIAN,I586,1
LITTLE_ENDIAN,I686,1
LITTLE_ENDIAN,LOONGARCH64,1
LITTLE_ENDIAN,MIPS64EL,1
LITTLE_ENDIAN,MIPSEL,1
LITTLE_ENDIAN,PPC64LE,1
LITTLE_ENDIAN,RISCV32,1
LITTLE_ENDIAN,RISCV64,1
LITTLE_ENDIAN,WASM32,1
LITTLE_ENDIAN,WASM64,1
LITTLE_ENDIAN,X86_64,1
BIG_ENDIAN,MIPS,1
BIG_ENDIAN,MIPS64,1
BIG_ENDIAN,PPC,1
BIG_ENDIAN,PPC64,1
BIG_ENDIAN,S390X,1
BIG_ENDIAN,SPARC,1
BIG_ENDIAN,SPARC64,1
```

<!-- mirror-end -->

And the same endianness groups visualized as a mindmap:

```{python:render}
:mirror:
from extra_platforms import ALL_ARCHITECTURES, BIG_ENDIAN, LITTLE_ENDIAN
from extra_platforms._docs import generate_traits_mindmap

print(generate_traits_mindmap([BIG_ENDIAN, LITTLE_ENDIAN, ALL_ARCHITECTURES]))
```

<!-- mirror -->

```mermaid
---
config: {"mindmap": {"padding": 5}}
---
mindmap
    ((🏛️ ALL_ARCHITECTURES))
        )⬇️ LITTLE_ENDIAN(
            (📱 AARCH64)
            (📱 ARM)
            (📱 ARMV5TEL)
            (📱 ARMV6L)
            (📱 ARMV7L)
            (📱 ARMV8L)
            (𝗶 I386)
            (𝗶 I586)
            (𝗶 I686)
            (🐉 LOONGARCH64)
            (🔲 MIPS64EL)
            (🔲 MIPSEL)
            (⚡ PPC64LE)
            (Ⅴ RISCV32)
            (Ⅴ RISCV64)
            (🌐 WASM32)
            (🌐 WASM64)
            (🖥️ X86_64)
        )⬆️ BIG_ENDIAN(
            (🔲 MIPS)
            (🔲 MIPS64)
            (⚡ PPC)
            (⚡ PPC64)
            (🏢 S390X)
            (☀️ SPARC)
            (☀️ SPARC64)
```

<!-- mirror-end -->

## Predefined architectures

```{eval-rst}
.. automodule:: extra_platforms.architecture_data
   :no-index:
```

```{python:render}
from extra_platforms import ALL_ARCHITECTURES, UNKNOWN_ARCHITECTURE
from extra_platforms._docs import generate_sphinx_directives

print(
    generate_sphinx_directives(
        list(ALL_ARCHITECTURES) + [UNKNOWN_ARCHITECTURE], "autodata", "symbol_id"
    )
)
```
