# bristol-id-remap

Библиотека перекодировки ID в чанках данных (списки словарей). Используется при репликации и выгрузке с подменой идентификаторов по витрине маппинга.

## Установка из GitHub

```toml
[project]
dependencies = ["bristol-id-remap"]

[tool.uv.sources]
bristol-id-remap = { git = "https://github.com/Frost3281/bristol-id-remap.git", tag = "v0.1.0" }
```

```bash
uv sync
```

## Использование

- Получить маппинг по HTTP из db-manage-microservice: `GET /db_transition/replication_remap/id_mapping`.
- В ответе ключи будут строками (JSON). Преобразовать: `load_mapping_from_json(response.json())`.
- Конфиг колонок задать у себя: список `RemapColumnConfig(column_name="...", parent_id=...)`.
- К каждому чанку перед записью в CSV/FTP применить: `apply_remap_to_chunk(chunk, remap_columns, mapping)`.
- Если направление перекодировки old_to_new, использовать маппинг как `invert_mapping(mapping)` (в витрине хранится new->old).

## Типы

- `IdMappingByParent`: `dict[int, dict[int, int]]` — parent_id -> (base_id_new -> base_id_old).
- `RemapColumnConfig`: dataclass `column_name: str`, `parent_id: int`.
