import pytest
from rpg_generator.services.llm_service import parse_llm_json


def test_parse_clean_json():
    raw = '{"name": "Thorin", "race": "dwarf"}'
    result = parse_llm_json(raw)
    assert result["name"] == "Thorin"
    assert result["race"] == "dwarf"


def test_parse_json_with_code_block():
    raw = """```json
{"name": "Elara", "race": "elf"}
```"""
    result = parse_llm_json(raw)
    assert result["name"] == "Elara"


def test_parse_json_with_code_block_no_lang():
    raw = """```
{"name": "Grok", "race": "orc"}
```"""
    result = parse_llm_json(raw)
    assert result["name"] == "Grok"


def test_parse_invalid_json():
    with pytest.raises(ValueError, match="invalid JSON"):
        parse_llm_json("this is not json at all")


def test_parse_nested_json():
    raw = '{"name": "Flame Tongue", "properties": {"damage": "2d6", "type": "fire"}}'
    result = parse_llm_json(raw)
    assert result["properties"]["type"] == "fire"
