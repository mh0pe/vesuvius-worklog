# SPDX-License-Identifier: MIT
# Copyright (c) 2027 mh0pe
"""Commitizen version scheme for calendar-letter versions: YYYY.M.<letters>.

Examples: ``2027.1.a``, ``2027.1.z``, ``2027.1.aa``, ``2027.2.a``.
Uses bijective base-26 lowercase letters for intra-month revisions and rolls
over to ``<year>.<month>.a`` when the UTC calendar month advances.
"""
from __future__ import annotations

import os
import re
from datetime import datetime, timezone
from typing import Any, ClassVar

try:
    from packaging.version import InvalidVersion
except ImportError:  # pragma: no cover - packaging is installed with commitizen
    class InvalidVersion(ValueError):  # type: ignore[no-redef]
        """Fallback exception when ``packaging`` is unavailable."""


def _rev_to_int(rev: str) -> int:
    if not rev or not rev.isascii() or not rev.isalpha() or not rev.islower():
        raise InvalidVersion(f"Invalid revision letters: {rev!r}")
    value = 0
    for ch in rev:
        value = value * 26 + (ord(ch) - ord("a") + 1)
    return value


def _int_to_rev(num: int) -> str:
    if num < 1:
        raise ValueError(f"Revision number must be >= 1, got {num}")
    chars: list[str] = []
    n = num
    while n > 0:
        n, rem = divmod(n - 1, 26)
        chars.append(chr(ord("a") + rem))
    return "".join(reversed(chars))


def _target_year_month() -> tuple[int, int]:
    override = os.environ.get("CZ_CALVER_DATE", "").strip()
    if override:
        match = re.fullmatch(r"(\d{4})[.-](0?[1-9]|1[0-2])", override)
        if not match:
            raise ValueError(
                f"Invalid CZ_CALVER_DATE {override!r}; expected YYYY-MM or YYYY.M"
            )
        return int(match.group(1)), int(match.group(2))
    now = datetime.now(timezone.utc)
    return now.year, now.month


class YearMonthLetterScheme:
    """Commitizen VersionProtocol implementation for ``year.month.revisionLetter``."""

    # Single named group only so commitizen.tags.TagRules avoids duplicate groups.
    parser: ClassVar[re.Pattern[str]] = re.compile(
        r"v?(?P<version>\d{4}\.(?:0?[1-9]|1[0-2])\.[a-z]+)"
    )

    def __init__(self, version: str) -> None:
        raw = str(version).strip()
        match = self.parser.fullmatch(raw)
        if not match:
            raise InvalidVersion(f"Invalid year.month.revisionLetter version: {version!r}")
        normalized = match.group("version")
        year_s, month_s, rev = normalized.split(".")
        self.year = int(year_s)
        self.month = int(month_s)
        self.rev_num = _rev_to_int(rev)
        self.rev = rev

    def __str__(self) -> str:
        return f"{self.year}.{self.month}.{self.rev}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({str(self)!r})"

    @property
    def scheme(self) -> type[YearMonthLetterScheme]:
        return type(self)

    @property
    def release(self) -> tuple[int, int, int]:
        return (self.year, self.month, self.rev_num)

    @property
    def major(self) -> int:
        return self.year

    @property
    def minor(self) -> int:
        return self.month

    @property
    def micro(self) -> int:
        return self.rev_num

    @property
    def is_prerelease(self) -> bool:
        return False

    @property
    def prerelease(self) -> None:
        return None

    @property
    def public(self) -> str:
        return str(self)

    @property
    def local(self) -> None:
        return None

    def _cmp_key(self, other: object) -> tuple[int, int, int] | None:
        if not isinstance(other, YearMonthLetterScheme):
            return None
        return other.release

    def __eq__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release == key

    def __ne__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release != key

    def __lt__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release < key

    def __le__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release <= key

    def __gt__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release > key

    def __ge__(self, other: object) -> bool:
        key = self._cmp_key(other)
        if key is None:
            return NotImplemented
        return self.release >= key

    def bump(
        self,
        increment: str | None = None,
        prerelease: str | None = None,
        prerelease_offset: int = 0,
        devrelease: int | None = None,
        is_local_version: bool = False,
        build_metadata: str | None = None,
        exact_increment: bool = False,
    ) -> YearMonthLetterScheme:
        target_year, target_month = _target_year_month()
        if (target_year, target_month) > (self.year, self.month):
            return type(self)(f"{target_year}.{target_month}.a")
        next_rev = _int_to_rev(self.rev_num + 1)
        return type(self)(f"{self.year}.{self.month}.{next_rev}")
