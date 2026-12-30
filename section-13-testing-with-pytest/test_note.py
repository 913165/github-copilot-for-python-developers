import os

import pytest


@pytest.fixture
def note_file():
    with open("note.txt", "w") as file:
        file.write("buy milk")
    yield "note.txt"
    os.remove("note.txt")


def test_note(note_file):
    with open(note_file) as file:
        assert file.read() == "buy milk"
