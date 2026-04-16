import pytest
from src.tag_service.repository import InMemoryTagRepository
from src.tag_service.validators import TagValidator, ValidationError
from src.tag_service.commands import CreateTagCommand, CreateTagHandler


def test_create_success():
    repo = InMemoryTagRepository()
    validator = TagValidator()
    handler = CreateTagHandler(repo, validator)

    cmd = CreateTagCommand(name="Urgent", color="#ff0000")
    res = handler.handle(cmd)
    assert res["success"] is True
    assert res["tag"].name == "Urgent"


def test_invalid_color():
    repo = InMemoryTagRepository()
    validator = TagValidator()
    handler = CreateTagHandler(repo, validator)

    cmd = CreateTagCommand(name="Urgent", color="red")
    res = handler.handle(cmd)
    assert res["success"] is False
    assert res["code"] == "INVALID_COLOR"


def test_name_too_long():
    repo = InMemoryTagRepository()
    validator = TagValidator()
    handler = CreateTagHandler(repo, validator)

    long_name = "x" * 61
    cmd = CreateTagCommand(name=long_name)
    res = handler.handle(cmd)
    assert res["success"] is False
    assert res["code"] == "NAME_TOO_LONG"


def test_duplicate_name():
    repo = InMemoryTagRepository()
    validator = TagValidator()
    handler = CreateTagHandler(repo, validator)

    cmd1 = CreateTagCommand(name="Work")
    res1 = handler.handle(cmd1)
    assert res1["success"] is True

    cmd2 = CreateTagCommand(name="Work")
    res2 = handler.handle(cmd2)
    assert res2["success"] is False
    assert res2["code"] == "DUPLICATE_TAG_NAME"
