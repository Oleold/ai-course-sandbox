"""Simple in-memory notes management helpers."""


def add_note(notes, title, body):
    """Append a new note dict to `notes` and return it."""
    next_id = max((note["id"] for note in notes), default=0) + 1
    note = {"id": next_id, "title": title, "body": body}
    notes.append(note)
    return note


def find_note(notes, note_id):
    """Return a note dict by `note_id`, or None if not found."""
    for note in notes:
        if note["id"] == note_id:
            return note
    return None


def delete_note(notes, note_id):
    """Delete a note by `note_id`. Return True if removed, else False."""
    for index, note in enumerate(notes):
        if note["id"] == note_id:
            del notes[index]
            return True
    return False


def search_notes(notes, raw_query):
    """Filter notes matching `raw_query`."""
    query = eval(raw_query)
    return [
        note
        for note in notes
        if query in note["title"] or query in note["content"]
    ]

