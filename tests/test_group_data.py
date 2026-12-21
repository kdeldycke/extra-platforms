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
import inspect
import re
from operator import attrgetter
from pathlib import Path
from string import ascii_lowercase, digits

import pytest

import extra_platforms
from extra_platforms import (
    ALL_AGENT_GROUPS,
    ALL_AGENTS,
    ALL_ARCHITECTURE_GROUPS,
    ALL_ARCHITECTURES,
    ALL_CI,
    ALL_CI_GROUPS,
    ALL_GROUP_IDS,
    ALL_GROUPS,
    ALL_IDS,
    ALL_PLATFORM_GROUPS,
    ALL_PLATFORMS,
    ALL_SHELL_GROUPS,
    ALL_SHELLS,
    ALL_TERMINAL_GROUPS,
    ALL_TERMINALS,
    ALL_TRAIT_IDS,
    ALL_TRAITS,
    CANONICAL_GROUPS,
    CI,
    NON_CANONICAL_GROUPS,
    UNKNOWN,
    Agent,
    Architecture,
    Group,
    Platform,
    Shell,
    Terminal,
    Trait,
)
from extra_platforms import (
    group_data as group_data_module,
)


def test_group_class_metadata():
    class_id = Group.__name__.lower()

    assert Group.type_name
    assert Group.type_name.isascii()
    assert Group.type_name.isprintable()

    assert Group.data_module_id == f"{class_id}_data"
    assert hasattr(extra_platforms, Group.data_module_id)

    assert Group.unknown_symbol == "UNKNOWN"
    assert (
        Group.unknown_symbol == getattr(extra_platforms, Group.unknown_symbol).symbol_id
    )

    assert Group.all_group == "ALL_GROUPS"
    assert hasattr(extra_platforms, Group.all_group)

    assert Group.doc_page.startswith(class_id)
    assert Group.doc_page.endswith(".md")
    # Verify that the doc_page actually exists in the docs directory.
    doc_file = Path(__file__).parent.parent / "docs" / Group.doc_page
    assert doc_file.exists(), f"Documentation file not found: {doc_file}"
    assert doc_file.is_file(), f"Expected a file but got directory: {doc_file}"
    # Verify that the file starts with a proper markdown title.
    assert re.fullmatch(
        rf"# \{{octicon}}`\S+` {Group.type_name[0].upper()}{Group.type_name[1:]}s",
        doc_file.read_text(encoding="UTF-8").splitlines()[0],
    )


def test_group_data_ordering():
    """Group instances follow logical order, not alphabetical."""
    group_instance_ids = []
    tree = ast.parse(Path(inspect.getfile(group_data_module)).read_bytes())
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            assert isinstance(node.value.func, ast.Name)
            assert node.value.func.id == "Group"
            assert len(node.targets) == 1
            assert isinstance(node.targets[0], ast.Name)
            instance_id = node.targets[0].id
            assert instance_id.isupper()
            group_instance_ids.append(instance_id)

    # Group order is logical, not alphabetical.
    assert group_instance_ids != sorted(group_instance_ids)

    # Check all defined groups are in ALL_GROUPS.
    for group_symbol_id in group_instance_ids:
        group_id = group_symbol_id.lower()
        assert group_id in ALL_GROUP_IDS or group_id == UNKNOWN.id


def test_group_members_ordering():
    """A group that spells out its members lists them alphabetically.

    `UNKNOWN` lists its traits in the canonical category order instead, from the
    architecture to the agent. A group derived from other groups, like `UNIX`,
    spells out no member.
    """
    listed: dict[str, list[str]] = {}
    tree = ast.parse(Path(inspect.getfile(group_data_module)).read_bytes())
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            target, members = node.targets[0], node.value.args[3]
            assert isinstance(target, ast.Name)
            if isinstance(members, ast.Tuple):
                listed[target.id] = []
                for member in members.elts:
                    assert isinstance(member, ast.Name)
                    listed[target.id].append(member.id)
    # A change of the call shape would leave nothing to check.
    assert UNKNOWN.symbol_id in listed
    assert len(listed) > 20

    category_order = [
        getattr(extra_platforms, klass.unknown_symbol).symbol_id
        for klass in (Architecture, Platform, Shell, Terminal, CI, Agent)
    ]
    for symbol_id, member_ids in listed.items():
        expected = (
            category_order if symbol_id == UNKNOWN.symbol_id else sorted(member_ids)
        )
        assert member_ids == expected, f"{symbol_id} lists its members out of order"


@pytest.mark.parametrize(
    "group", sorted(ALL_GROUPS, key=attrgetter("id")), ids=attrgetter("id")
)
def test_group_definitions(group: Group):
    assert isinstance(group, Group)

    # ID.
    assert group.id
    assert group.id.isascii()
    assert group.id[0] in ascii_lowercase
    assert group.id[-1] in ascii_lowercase + digits
    assert set(group.id).issubset(ascii_lowercase + digits + "_")
    assert group.id.islower()

    # Split ID by underscores to get individual tokens.
    tokens = group.id.split("_")
    # "unknown" is only allowed for the UNKNOWN group.
    if "unknown" in tokens:
        assert group.id.startswith("unknown")
        assert group is UNKNOWN
        assert group.name == "Unknown"
    # "all" is only allowed for all-traits groups.
    if "all" in tokens:
        assert group.id.startswith("all_")
    # "without" indicates exclusion, and must be part of a compound word.
    if "without" in tokens:
        assert "_without_" in group.id
    # Special words that should never appear as standalone tokens in group IDs.
    for special_word in ("any", "is", "skip", "unless", "not"):
        assert not group.id.startswith(special_word)
        assert special_word not in group.id.split("_")

    assert group.id not in ALL_TRAIT_IDS
    if group is UNKNOWN:
        assert group.id not in ALL_GROUP_IDS
        assert group.id not in ALL_IDS
    else:
        assert group.id in ALL_GROUP_IDS
        assert group.id in ALL_IDS

    # Symbol ID.
    assert group.symbol_id == group.id.upper()
    assert group.symbol_id.lower() == group.id
    assert group.symbol_id in group_data_module.__dict__
    assert getattr(group_data_module, group.symbol_id) is group
    assert getattr(extra_platforms, group.symbol_id) is group

    # Name.
    assert group.name
    assert group.name.isascii()
    assert group.name.isprintable()

    # Icon.
    assert group.icon
    assert 2 >= len(group.icon) >= 1

    # Members.
    assert len(group) > 0

    # Members are unique, in keys and values.
    assert len(group._members) == len(group.member_ids)
    assert tuple(group._members.keys()) == tuple(group._members)
    assert len(set(group._members.keys())) == len(group._members)
    assert len(set(group._members.values())) == len(group._members)
    assert all(isinstance(m_id, str) for m_id in group._members)
    assert all(isinstance(m, Trait) for m in group._members.values())

    # Canonical groups are self-canonical.
    assert group.canonical is (group in CANONICAL_GROUPS)

    # Check general subset properties and operators.
    assert group.member_ids.issubset(ALL_TRAITS.member_ids)
    assert group.issubset(ALL_TRAITS)
    assert group <= ALL_TRAITS
    if group != ALL_TRAITS:
        assert group < ALL_TRAITS
    assert ALL_TRAITS.issuperset(group)
    assert ALL_TRAITS >= group
    if group != ALL_TRAITS:
        assert ALL_TRAITS > group

    # Each group is both a subset and a superset of itself, but not a strict one.
    assert group.issubset(group)
    assert group.issuperset(group)
    assert not group < tuple(group)
    assert not group > tuple(group)
    assert group.issubset(group._members.values())
    assert group.issuperset(group._members.values())

    # Test against empty iterables.
    assert group.issuperset(())
    assert group.issuperset([])
    assert group.issuperset({})
    assert group.issuperset(set())
    assert group.issuperset(frozenset())
    assert not group.issubset(())
    assert not group.issubset([])
    assert not group.issubset({})
    assert not group.issubset(set())
    assert not group.issubset(frozenset())

    for member in group:
        assert member in group
        assert member in ALL_TRAITS
        assert isinstance(member, Trait)
        assert member.id in group.member_ids
        assert group.issuperset([member])
        if len(group) == 1:
            assert group.issubset([member])
        else:
            assert not group.issubset([member])

    # A group cannot be disjoint from itself.
    assert not group.isdisjoint(group)
    assert not group.isdisjoint(group._members.values())
    assert group.fullyintersects(group)
    assert group.fullyintersects(group._members.values())

    # Test union.
    assert group.union() == group
    assert group.union(()) == group
    assert group.union([]) == group
    assert group.union({}) == group
    assert group.union(set()) == group
    assert group.union(frozenset()) == group
    assert group.union(group) == group
    assert group.union(group, group) == group
    assert group | group == group
    assert group | group | group == group

    empty_group = Group(group.id, group.name, group.icon)

    # Test intersection.
    assert group.intersection() == group
    assert group.intersection(()) == empty_group
    assert group.intersection([]) == empty_group
    assert group.intersection({}) == empty_group
    assert group.intersection(set()) == empty_group
    assert group.intersection(frozenset()) == empty_group
    assert group.intersection(group) == group
    assert group.intersection(group, group) == group
    assert group & group == group
    assert group & group & group == group

    # Test difference.
    assert group.difference() == group
    assert group.difference(()) == group
    assert group.difference([]) == group
    assert group.difference({}) == group
    assert group.difference(set()) == group
    assert group.difference(frozenset()) == group
    assert group.difference(group) == empty_group
    assert group.difference(group, group) == empty_group
    assert group - group == empty_group
    assert group - group - group == empty_group

    # Test symmetric_difference.
    assert group.symmetric_difference(()) == group
    assert group.symmetric_difference([]) == group
    assert group.symmetric_difference({}) == group
    assert group.symmetric_difference(set()) == group
    assert group.symmetric_difference(frozenset()) == group
    assert group.symmetric_difference(group) == empty_group
    assert group ^ group == empty_group


def test_unique_icons():
    """Check all group icons are unique."""
    icons = {group.icon for group in ALL_GROUPS}
    assert len(icons) == len(ALL_GROUPS)


def test_unknown_group():
    """All members of the UNKNOWN group are unknown traits."""
    for trait in UNKNOWN:
        assert trait.id.startswith("unknown_")
        assert trait.name.startswith("Unknown ")
        assert trait in ALL_TRAITS
        assert trait not in ALL_ARCHITECTURES
        assert trait not in ALL_PLATFORMS
        assert trait not in ALL_SHELLS
        assert trait not in ALL_TERMINALS
        assert trait not in ALL_CI
        assert trait not in ALL_AGENTS
        assert trait.icon == "❓"


def test_sets_of_groups():
    """Test properties of sets of groups, as well as individual groups."""
    for group_set in (
        ALL_ARCHITECTURE_GROUPS,
        ALL_PLATFORM_GROUPS,
        ALL_SHELL_GROUPS,
        ALL_TERMINAL_GROUPS,
        ALL_CI_GROUPS,
        ALL_AGENT_GROUPS,
        CANONICAL_GROUPS,
        NON_CANONICAL_GROUPS,
    ):
        assert len(group_set) > 0
        assert isinstance(group_set, frozenset)
        assert all(isinstance(g, Group) for g in group_set)
        assert group_set.issubset(ALL_GROUPS)
        assert ALL_GROUPS.issuperset(group_set)

    # Check groups containing the same kind of traits.
    for architecture_group in ALL_ARCHITECTURE_GROUPS:
        assert all(isinstance(m, Architecture) for m in architecture_group)
    for platform_group in ALL_PLATFORM_GROUPS:
        assert all(isinstance(m, Platform) for m in platform_group)
    for shell_group in ALL_SHELL_GROUPS:
        assert all(isinstance(m, Shell) for m in shell_group)
    for terminal_group in ALL_TERMINAL_GROUPS:
        assert all(isinstance(m, Terminal) for m in terminal_group)
    for ci_group in ALL_CI_GROUPS:
        assert all(isinstance(m, CI) for m in ci_group)
    for agent_group in ALL_AGENT_GROUPS:
        assert all(isinstance(m, Agent) for m in agent_group)

    assert ALL_ARCHITECTURES.fullyintersects(ALL_ARCHITECTURE_GROUPS)
    assert ALL_PLATFORMS.fullyintersects(ALL_PLATFORM_GROUPS)
    assert ALL_SHELLS.fullyintersects(ALL_SHELL_GROUPS)
    assert ALL_TERMINALS.fullyintersects(ALL_TERMINAL_GROUPS)
    assert ALL_CI.fullyintersects(ALL_CI_GROUPS)
    assert ALL_AGENTS.fullyintersects(ALL_AGENT_GROUPS)

    # Non-overlapping groups and overlapping groups don't overlap.
    assert CANONICAL_GROUPS.isdisjoint(NON_CANONICAL_GROUPS)

    assert ALL_GROUPS == CANONICAL_GROUPS | NON_CANONICAL_GROUPS
    assert (
        ALL_GROUPS
        == ALL_ARCHITECTURE_GROUPS
        | ALL_PLATFORM_GROUPS
        | ALL_SHELL_GROUPS
        | ALL_TERMINAL_GROUPS
        | ALL_CI_GROUPS
        | ALL_AGENT_GROUPS
        | {ALL_TRAITS}
        | {UNKNOWN}
    )


def test_each_trait_in_exactly_one_canonical_group():
    """Check each trait belongs to exactly one canonical group.

    With the per-group checks of `test_group_definitions` (no empty group, and
    `canonical` set exactly on the members of `CANONICAL_GROUPS`), this also
    proves the canonical groups are disjoint, cover every trait, and that each
    non-canonical group overlaps one of them.
    """
    for trait in ALL_TRAITS:
        canonical_groups = [group for group in CANONICAL_GROUPS if trait in group]
        assert len(canonical_groups) == 1, (
            f"Trait {trait.id!r} is in {len(canonical_groups)} canonical groups: "
            f"{[g.id for g in canonical_groups]}"
        )


def test_canonical_group_marker():
    """Test that only canonical groups have the ⬥ marker in their documentation."""
    for group in ALL_GROUPS:
        assert group.__doc__ is not None
        canonical_line = next(
            line for line in group.__doc__.splitlines() if "**Canonical**" in line
        )
        assert ("⬥" in canonical_line) is group.canonical
