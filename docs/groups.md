# {octicon}`apps` Groups

```{py:currentmodule} extra_platforms
```

## Group usage

A {class}`~Group` is a collection of {class}`~Trait` instances (architectures, platforms, shells, terminals, CI systems, or agents). Groups support membership testing, iteration, and set-like operations.

### Membership testing

Check whether the current environment matches any member of a group:

```pycon
>>> from extra_platforms import is_linux
>>> is_linux()
True
```

Test if a specific trait belongs to a group. You can use both {class}`~Trait` instances and their string IDs:

```pycon
>>> from extra_platforms import LINUX, UBUNTU, MACOS
>>> UBUNTU in LINUX
True
>>> MACOS in LINUX
False
>>> "ubuntu" in LINUX
True
```

### Iteration

Groups are iterable and sized:

```pycon
>>> from extra_platforms import BSD
>>> len(BSD)
9
>>> for platform in BSD:
...     print(platform.id)
dragonfly_bsd
freebsd
hardenedbsd
ios
macos
midnightbsd
netbsd
openbsd
sunos
```

### Set operations

Groups support standard set operations, returning new {class}`~Group` instances:

```pycon
>>> from extra_platforms import BSD, BSD_WITHOUT_MACOS, LINUX, MACOS
>>> only_macos = BSD.difference(BSD_WITHOUT_MACOS)
>>> only_macos.member_ids
frozenset({'macos'})
>>> combined = BSD.union(LINUX)
>>> MACOS in combined
True
```

Set operations also have operator overloads for more concise syntax:

```pycon
>>> from extra_platforms import BSD, BSD_WITHOUT_MACOS, LINUX, MACOS
>>> only_macos = BSD - BSD_WITHOUT_MACOS
>>> only_macos.member_ids
frozenset({'macos'})
>>> combined = BSD | LINUX
>>> MACOS in combined
True
```

Available operations: {meth}`~Group.union` (`|`), {meth}`~Group.intersection` (`&`), {meth}`~Group.difference` (`-`), {meth}`~Group.symmetric_difference` (`^`), {meth}`~Group.issubset`, {meth}`~Group.issuperset`, and {meth}`~Group.isdisjoint`.

### Mutating-style operations

Groups are immutable (frozen dataclasses), but provide methods that return new instances:

```pycon
>>> from extra_platforms import BSD, AIX
>>> extended = BSD.add(AIX)
>>> AIX in extended
True
>>> AIX in BSD
False
>>> shrunk = BSD.remove("macos")
>>> "macos" in shrunk
False
```

See also: {meth}`~Group.discard`, {meth}`~Group.pop`, {meth}`~Group.clear`, and {meth}`~Group.copy`.

### Creating custom groups

Build new groups from scratch or by combining existing ones:

```pycon
>>> from extra_platforms import Group, UBUNTU, DEBIAN, MACOS
>>> my_targets = Group("my_targets", "My Targets", "🎯", (UBUNTU, DEBIAN, MACOS))
>>> len(my_targets)
3
```

```{hint}
You can check my other Meta Package Manager project for a real life example, where I use {class}`~Group` to [manage families of target platforms](https://github.com/kdeldycke/meta-package-manager/blob/main/meta_package_manager/platforms.py) for software packaging.
```

### Reducing traits to groups

The {func}`~reduce` function finds the minimal set of groups and traits that covers a given collection:

```pycon
>>> from extra_platforms import (
...     reduce,
...     DRAGONFLY_BSD,
...     FREEBSD,
...     HARDENEDBSD,
...     IOS,
...     MACOS,
...     MIDNIGHTBSD,
...     NETBSD,
...     OPENBSD,
...     SUNOS,
... )
>>> reduce([
...     DRAGONFLY_BSD,
...     FREEBSD,
...     HARDENEDBSD,
...     IOS,
...     MACOS,
...     MIDNIGHTBSD,
...     NETBSD,
...     OPENBSD,
...     SUNOS,
... ])
frozenset({Group(id='bsd', name='All BSD')})
```

## All groups

All recognized groups and their properties:

```{python:render}
:mirror:
from extra_platforms import ALL_GROUPS
from extra_platforms._docs import generate_group_table

print(generate_group_table(ALL_GROUPS))
```

<!-- mirror -->

| Icon | Symbol                       | Description                                                             | [Detection](detection.md)    | {attr}`Canonical <Group.canonical>` |
| :--: | :--------------------------- | :---------------------------------------------------------------------- | :--------------------------- | :---------------------------------: |
|  🧠  | {data}`~ALL_AGENTS`          | All AI coding agents                                                    | {func}`~is_any_agent`        |                  ⬥                  |
|  🏛️  | {data}`~ALL_ARCHITECTURES`   | All architectures                                                       | {func}`~is_any_architecture` |                                     |
|  📱  | {data}`~ALL_ARM`             | ARM architectures                                                       | {func}`~is_any_arm`          |                  ⬥                  |
|  ♺   | {data}`~ALL_CI`              | All CI systems                                                          | {func}`~is_any_ci`           |                  ⬥                  |
|  🔲  | {data}`~ALL_MIPS`            | MIPS architectures                                                      | {func}`~is_any_mips`         |                  ⬥                  |
|  ⚙️  | {data}`~ALL_PLATFORMS`       | All platforms                                                           | {func}`~is_any_platform`     |                                     |
|  🐚  | {data}`~ALL_SHELLS`          | All shells                                                              | {func}`~is_any_shell`        |                                     |
|  ☀️  | {data}`~ALL_SPARC`           | SPARC architectures                                                     | {func}`~is_any_sparc`        |                  ⬥                  |
|  💻  | {data}`~ALL_TERMINALS`       | All terminals                                                           | {func}`~is_any_terminal`     |                                     |
|  ⁕   | {data}`~ALL_TRAITS`          | All architectures, platforms, shells, terminals, CI systems, and agents | {func}`~is_any_trait`        |                                     |
|  🪟  | {data}`~ALL_WINDOWS`         | All Windows                                                             | {func}`~is_any_windows`      |                  ⬥                  |
|  ³²  | {data}`~ARCH_32_BIT`         | 32-bit architectures                                                    | {func}`~is_arch_32_bit`      |                                     |
|  ⁶⁴  | {data}`~ARCH_64_BIT`         | 64-bit architectures                                                    | {func}`~is_arch_64_bit`      |                                     |
|  ⬆️  | {data}`~BIG_ENDIAN`          | Big-endian architectures                                                | {func}`~is_big_endian`       |                                     |
|  💲  | {data}`~BOURNE_SHELLS`       | Bourne-compatible shells                                                | {func}`~is_bourne_shells`    |                  ⬥                  |
|  Ⓑ   | {data}`~BSD`                 | All BSD                                                                 | {func}`~is_bsd`              |                  ⬥                  |
|  🅑   | {data}`~BSD_WITHOUT_DARWIN`  | All BSD excluding Darwin                                                | {func}`~is_bsd_not_darwin`   |                                     |
|  🅱️  | {data}`~BSD_WITHOUT_MACOS`   | All BSD excluding macOS                                                 | {func}`~is_bsd_not_macos`    |                                     |
|  🅲   | {data}`~C_SHELLS`            | C shells                                                                | {func}`~is_c_shells`         |                  ⬥                  |
|  Ⓓ   | {data}`~DARWIN`              | All Darwin                                                              | {func}`~is_darwin`           |                                     |
|  🎮  | {data}`~GPU_TERMINALS`       | GPU-accelerated terminals                                               | {func}`~is_gpu_terminals`    |                  ⬥                  |
|  🏢  | {data}`~IBM_MAINFRAME`       | IBM mainframe                                                           | {func}`~is_ibm_mainframe`    |                  ⬥                  |
|  🐧  | {data}`~LINUX`               | Linux distributions                                                     | {func}`~is_linux`            |                  ⬥                  |
|  ≚   | {data}`~LINUX_LAYERS`        | Linux compatibility layers                                              | {func}`~is_linux_layers`     |                  ⬥                  |
|  🐣  | {data}`~LINUX_LIKE`          | All Linux & compatibility layers                                        | {func}`~is_linux_like`       |                                     |
|  ⬇️  | {data}`~LITTLE_ENDIAN`       | Little-endian architectures                                             | {func}`~is_little_endian`    |                                     |
|  🐉  | {data}`~LOONGARCH`           | LoongArch                                                               | {func}`~is_loongarch`        |                  ⬥                  |
|  ⧉   | {data}`~MULTIPLEXERS`        | Terminal multiplexers                                                   | {func}`~is_multiplexers`     |                  ⬥                  |
|  ▦   | {data}`~NATIVE_TERMINALS`    | Native terminal emulators                                               | {func}`~is_native_terminals` |                  ⬥                  |
|  🅟   | {data}`~OTHER_POSIX`         | Other POSIX-compliant platforms                                         | {func}`~is_other_posix`      |                  ⬥                  |
|  ◇   | {data}`~OTHER_SHELLS`        | Other shells                                                            | {func}`~is_other_shells`     |                  ⬥                  |
|  ⚡  | {data}`~POWERPC`             | PowerPC family                                                          | {func}`~is_powerpc`          |                  ⬥                  |
|  Ⅴ   | {data}`~RISCV`               | RISC-V family                                                           | {func}`~is_riscv`            |                  ⬥                  |
|  𝐕   | {data}`~SYSTEM_V`            | AT&T System Five                                                        | {func}`~is_system_v`         |                  ⬥                  |
|  ⨷   | {data}`~UNIX`                | All Unix                                                                | {func}`~is_unix`             |                                     |
|  ≛   | {data}`~UNIX_LAYERS`         | Unix compatibility layers                                               | {func}`~is_unix_layers`      |                  ⬥                  |
|  ⊠   | {data}`~UNIX_WITHOUT_DARWIN` | All Unix excluding Darwin                                               | {func}`~is_unix_not_darwin`  |                                     |
|  ⨂   | {data}`~UNIX_WITHOUT_MACOS`  | All Unix excluding macOS                                                | {func}`~is_unix_not_macos`   |                                     |
|  ❓  | {data}`~UNKNOWN`             | Unknown                                                                 | {func}`~is_unknown`          |                  ⬥                  |
|  ⬢   | {data}`~WEB_TERMINALS`       | Web-based terminals                                                     | {func}`~is_web_terminals`    |                  ⬥                  |
|  🌐  | {data}`~WEBASSEMBLY`         | WebAssembly                                                             | {func}`~is_webassembly`      |                  ⬥                  |
|  ⌨️  | {data}`~WINDOWS_SHELLS`      | Windows shells                                                          | {func}`~is_windows_shells`   |                  ⬥                  |
|  𝘅   | {data}`~X86`                 | x86 family                                                              | {func}`~is_x86`              |                  ⬥                  |

```{hint}
Canonical groups are non-overlapping groups that together cover all
recognized traits. They are marked with a ⬥ icon in the table above.

Other groups are provided for convenience, but overlap with each other or
with canonical groups.
```

<!-- mirror-end -->

## Predefined groups

```{python:render}
from extra_platforms import ALL_GROUPS
from extra_platforms._docs import generate_sphinx_directives

print(generate_sphinx_directives(ALL_GROUPS, "autodata", "symbol_id"))
```

## Group collections

```{eval-rst}
.. The values stay hidden: Group orders by subset, which cannot sort a set of
   groups, so autodoc would print their members in a new order on every build.

.. autodata:: extra_platforms.group_data.ALL_AGENT_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_ARCHITECTURE_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_CI_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_PLATFORM_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_SHELL_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.ALL_TERMINAL_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.CANONICAL_GROUPS
   :no-value:
.. autodata:: extra_platforms.group_data.NON_CANONICAL_GROUPS
   :no-value:
```

## ID collections

```{eval-rst}
.. autodata:: extra_platforms.group_data.ALL_GROUP_IDS
.. autodata:: extra_platforms.group_data.ALL_IDS
.. autodata:: extra_platforms.group_data.ALL_TRAIT_IDS
```

## Trait and group operations

```{eval-rst}
.. Autodoc reads the docstring of types.UnionType off a re-exported union alias,
   so this entry carries its own text.

.. py:data:: NestedReferences

   Type for arbitrary nested references to traits and groups. A reference is a
   trait, a group, a trait or group ID, or ``None``. Any iterable can nest
   references, to any depth.

.. autofunction:: extra_platforms.extract_members
.. autofunction:: extra_platforms.traits_from_ids
.. autofunction:: extra_platforms.groups_from_ids
.. autofunction:: extra_platforms.reduce
```

## Group implementation

```{eval-rst}
.. autoclass:: extra_platforms.Group
   :members:
   :private-members:
   :special-members:
   :show-inheritance:
```

```{eval-rst}
.. autoclasstree:: extra_platforms.group
   :strict:
```

```{python:render}
from extra_platforms._docs import generate_group_module_automodule

print(generate_group_module_automodule())
```

```{python:render}
from extra_platforms import ALL_GROUPS
from extra_platforms._docs import generate_group_data_module_automodule

print(generate_group_data_module_automodule(ALL_GROUPS))
```
