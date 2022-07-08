from dataclasses import dataclass, field
from datetime import datetime
from typing import Iterable, List


@dataclass
class PromptEntry:
    title: str
    body: str
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)

    def summary(self) -> str:
        """Return a compact string that captures the prompt essence."""
        return f"{self.title} [{', '.join(self.tags)}]" if self.tags else self.title

    def add_tags(self, new_tags: Iterable[str]) -> None:
        """Add tags without duplicating existing ones."""
        for tag in new_tags:
            if tag not in self.tags:
                self.tags.append(tag)
