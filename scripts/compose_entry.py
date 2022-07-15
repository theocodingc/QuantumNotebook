from pathlib import Path

from photolog.entry import PromptEntry


NOTE_DIVIDER = "**Follow-up:**"


def read_template(path: Path) -> str:
    return path.read_text()


def build_entry_from_template(path: Path) -> PromptEntry:
    raw = read_template(path)
    title_line = raw.strip().splitlines()[0]
    body = raw.split(NOTE_DIVIDER)[0].strip()
    entry = PromptEntry(title=title_line, body=body)
    entry.add_tags(["from-template", "daily-log"])
    return entry


if __name__ == "__main__":
    template_path = Path("templates/daily_note.md")
    entry = build_entry_from_template(template_path)
    print(entry.summary())
