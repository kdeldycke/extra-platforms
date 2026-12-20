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

"""Every `pycon` example of the readme and of the `docs/` pages runs.

Each page runs as one session: its blocks share their names, in page order.

Some examples show what one machine answered, like `current_platform()` on a Mac.
That output changes from host to host, so only its kind is compared: a boolean
with a boolean, a `Platform(...)` with a `Platform(...)`. An example is
host-dependent when it calls a detection function, reads `.current`, `.info()` or
`__version__`, or uses a name that a host-dependent example assigned.

A set or a mapping compares as the sorted list of its items: a `frozenset` prints
in hash order, and the pages print a long output one item per line.
"""

from __future__ import annotations

import doctest
import re
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).parent.parent

PYCON_BLOCK = re.compile(
    r"^```(?:pycon|\{code-block\} pycon)\n(.*?)^```", re.MULTILINE | re.DOTALL
)
"""A `pycon` fence or `code-block` directive, with its content as the first group."""

HOST_PROBE = re.compile(
    r"\b(?:current_\w+|is_\w+|machine_architecture)\(|\.current\b|\.info\(\)"
    r"|__version__"
)
"""Source of an example whose output depends on the host or on the release."""

ASSIGNMENT = re.compile(r"^(\w+)\s*=(?!=)")
"""An example that assigns a name, as its first group."""

HOST_DEPENDENT = doctest.register_optionflag("EXTRA_PLATFORMS_HOST_DEPENDENT")
"""Option flag set on each host-dependent example, read by `ExampleChecker`."""

PAGES = tuple(
    page
    for page in (
        PROJECT_ROOT / "readme.md",
        *sorted((PROJECT_ROOT / "docs").glob("*.md")),
    )
    if PYCON_BLOCK.search(page.read_text(encoding="UTF-8"))
)
"""The pages that hold at least one `pycon` block."""


def _items(text: str) -> tuple[str, list[str]] | None:
    """Return the type and the sorted items of a set or mapping repr.

    Return `None` when `text` is not such a repr.
    """
    flat = " ".join(text.split())
    match = re.fullmatch(r"(frozenset|mappingproxy)?\(?\{(.*)\}\)?", flat)
    if match is None:
        return None
    body = match.group(2)
    items = []
    depth = start = 0
    quote = None
    for index, char in enumerate(body):
        if quote:
            if char == quote:
                quote = None
        elif char in "'\"":
            quote = char
        elif char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        elif char == "," and not depth:
            items.append(body[start:index].strip())
            start = index + 1
    items.append(body[start:].strip())
    return str(match.group(1) or ""), sorted(item for item in items if item)


def _kind(text: str) -> str:
    """Return the kind of value that a repr prints.

    A constant like `None` is its own kind.
    """
    flat = text.strip()
    if flat in ("True", "False"):
        return "bool"
    if flat.startswith(("'", '"')):
        return "str"
    if flat.startswith("{"):
        return "{}"
    match = re.match(r"\w+(?=\()", flat)
    return match.group() if match else flat


class ExampleChecker(doctest.OutputChecker):
    """Compare sets and mappings by their items, host-dependent output by kind."""

    def check_output(self, want: str, got: str, optionflags: int) -> bool:
        if super().check_output(want, got, optionflags):
            return True
        if optionflags & HOST_DEPENDENT:
            return _kind(want) == _kind(got)
        expected = _items(want)
        return expected is not None and expected == _items(got)


@pytest.mark.parametrize(
    "page", PAGES, ids=lambda page: page.relative_to(PROJECT_ROOT).as_posix()
)
def test_page_examples(page: Path) -> None:
    """The examples of `page` run, and print what the page shows."""
    text = page.read_text(encoding="UTF-8")
    parser = doctest.DocTestParser()
    runner = doctest.DocTestRunner(
        checker=ExampleChecker(),
        optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE,
    )
    names: dict = {}
    tainted: set[str] = set()
    reports: list[str] = []
    for block in PYCON_BLOCK.finditer(text):
        lineno = text.count("\n", 0, block.start()) + 1
        session = parser.get_doctest(
            block.group(1), names, page.name, str(page), lineno
        )
        for example in session.examples:
            if HOST_PROBE.search(example.source) or any(
                re.search(rf"\b{name}\b", example.source) for name in tainted
            ):
                example.options[HOST_DEPENDENT] = True
                assigned = ASSIGNMENT.match(example.source)
                if assigned:
                    tainted.add(assigned.group(1))
        runner.run(session, out=reports.append, clear_globs=False)
        names = session.globs

    assert not reports, "".join(reports)
