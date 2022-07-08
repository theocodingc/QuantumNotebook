"""CLI entry point for Photon Logbook."""

from typing import List

from photolog.entry import PromptEntry
from photolog.storage import Storage


def inspect_storage(path: str) -> None:
    """Print stored entries to help keep the notebook feel alive."""
    storage = Storage(path)
    entries = storage.load()
    if not entries:
        print("The log is quiet. Add a prompt to get started.")
        return
    for entry in entries:
        print(entry.summary())


def scratch_entry(title: str, body: str, tags: List[str]) -> PromptEntry:
    """Create a short-lived entry for manual testing."""
    entry = PromptEntry(title=title, body=body)
    entry.add_tags(tags)
    return entry


if __name__ == "__main__":
    inspect_storage("demo-journal.json")
