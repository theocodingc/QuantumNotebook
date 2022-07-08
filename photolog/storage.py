import json
from pathlib import Path
from typing import List

from photolog.entry import PromptEntry


class Storage:
    """Basic JSON-backed storage for Photon Logbook snippets."""

    def __init__(self, path: Path | str = "journal.json"):
        self.path = Path(path)
        self.entries: List[PromptEntry] = []
        self._ensure_file()

    def _ensure_file(self) -> None:
        if not self.path.exists():
            self.path.write_text("[]")

    def load(self) -> List[PromptEntry]:
        raw = json.loads(self.path.read_text())
        self.entries = [PromptEntry(**entry) for entry in raw]
        return self.entries

    def add(self, entry: PromptEntry) -> None:
        self.entries.append(entry)
        self._persist()

    def _persist(self) -> None:
        payload = [
            {
                "title": e.title,
                "body": e.body,
                "tags": e.tags,
                "created_at": e.created_at.isoformat(),
            }
            for e in self.entries
        ]
        self.path.write_text(json.dumps(payload, indent=2))
