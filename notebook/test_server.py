import sqlite3
import tempfile
import unittest
from pathlib import Path

from server import Store


class NotebookTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "notes.sqlite"
        self.store = Store(self.path)
        self.note = dict(event_id="event-1", run="R-17", sample="X", text="The ink spread upward.",
                         source="manual", kind="observation")

    def test_save_replay_and_reopen(self):
        first = self.store.save(self.note)
        self.assertEqual(first, self.store.save(self.note))
        self.assertEqual([first], Store(self.path).entries("R-17"))
        self.assertEqual([], self.store.entries("R-18"))
        self.assertTrue(first["created_at"])

    def test_event_conflict(self):
        self.store.save(self.note)
        with self.assertRaises(ValueError):
            self.store.save(dict(self.note, text="Another observation"))
        self.assertEqual(1, len(self.store.entries("R-17")))

    def test_storage_failure(self):
        self.path.unlink()
        with self.assertRaises(sqlite3.Error):
            self.store.save(self.note)
