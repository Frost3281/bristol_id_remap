"""Типы для перекодировки ID."""

from dataclasses import dataclass
from typing import TypeAlias

IdMappingByParent: TypeAlias = dict[int, dict[int, int]]


@dataclass(frozen=True)
class RemapColumnConfig:
    """Конфиг перекодировки одной колонки: имя колонки и parent_id сущности."""

    column_name: str
    parent_id: int
