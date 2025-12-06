from threading import Lock

# Singleton Repository Pattern
class NoteRepository:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._init()
        return cls._instance

    def _init(self):
        self._notes = []
        self._next_id = 1
        self._repo_lock = Lock()

    def get_notes(self):
        with self._repo_lock:
            return [note.copy() for note in self._notes]

    def add_note(self, text: str):
        if len(text) > 300:
            raise ValueError('Max 300 characters allowed')

        with self._repo_lock:
            note = {'id': self._next_id, 'text': text}
            self._next_id += 1
            self._notes.append(note)
            return note.copy()

    def delete_note(self, note_id: int):
        with self._repo_lock:
            for i, note in enumerate(self._notes):
                if note['id'] == note_id:
                    return self._notes.pop(i)
        return None
