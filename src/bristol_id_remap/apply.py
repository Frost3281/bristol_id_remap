"""Применение маппинга ID к чанкам строк."""

from typing import Any

from bristol_id_remap.types import IdMappingByParent, RemapColumnConfig


def apply_remap_to_chunk(
    chunk: list[dict[str, Any]],
    remap_columns: list[RemapColumnConfig],
    mapping: IdMappingByParent,
) -> list[dict[str, Any]]:
    """
    Перекодирует ID в чанке. Значения, отсутствующие в маппинге, не меняются.
    """
    if not remap_columns:
        return chunk

    result: list[dict[str, Any]] = []
    for row_data in chunk:
        new_row = dict(row_data)
        for remap_entry in remap_columns:
            column_name = remap_entry.column_name
            parent_id = remap_entry.parent_id
            if column_name not in new_row:
                continue
            value = new_row[column_name]
            if value is None:
                continue
            try:
                id_key = int(value)
            except (TypeError, ValueError):
                continue
            parent_mapping = mapping.get(parent_id)
            if parent_mapping is not None and id_key in parent_mapping:
                new_row[column_name] = parent_mapping[id_key]
        result.append(new_row)
    return result


def invert_mapping(mapping: IdMappingByParent) -> IdMappingByParent:
    """Оборачивает маппинг: new->old становится old->new (для направления old_to_new)."""
    inverted: IdMappingByParent = {}
    for parent_id, inner in mapping.items():
        inverted[parent_id] = {v: k for k, v in inner.items()}
    return inverted


def load_mapping_from_json(data: dict[str, Any]) -> IdMappingByParent:
    """
    Преобразует маппинг из JSON (ключи приходят строками) в IdMappingByParent.
    """
    result: IdMappingByParent = {}
    for parent_key, inner in data.items():
        parent_id = int(parent_key)
        result[parent_id] = {int(k): int(v) for k, v in inner.items()}
    return result
