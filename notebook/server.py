"""A local, single-workstation notebook for the ink handoff demo."""
import argparse
import json
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
DB = HERE.parent / ".notebook-data" / "notes.sqlite"
RUN = re.compile(r"R-[0-9]{1,6}")
FIELDS = ("event_id", "run", "sample", "text", "source", "kind")


class Store:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS notes (
                event_id TEXT PRIMARY KEY, run TEXT NOT NULL, sample TEXT NOT NULL,
                text TEXT NOT NULL, source TEXT NOT NULL, kind TEXT NOT NULL,
                created_at TEXT NOT NULL)""")

    def entries(self, run):
        if not RUN.fullmatch(run):
            raise ValueError("Check the run ID.")
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            return [dict(row) for row in db.execute(
                "SELECT * FROM notes WHERE run=? ORDER BY rowid DESC", (run,))]

    def save(self, data):
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) for k in FIELDS):
            raise ValueError("Check the entry type and source.")
        record = {k: data[k].strip() for k in FIELDS}
        if (not RUN.fullmatch(record["run"]) or record["sample"] != "X"
                or not 1 <= len(record["text"]) <= 2000
                or not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", record["event_id"])
                or record["source"] not in ("manual", "caption_copy")
                or record["kind"] not in ("observation", "handoff")):
            raise ValueError("Check the sample and entry text.")
        timestamp = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.row_factory = sqlite3.Row
            db.execute("INSERT INTO notes VALUES (?, ?, ?, ?, ?, ?, ?) ON CONFLICT(event_id) DO NOTHING",
                       (*record.values(), timestamp))
            row = dict(db.execute("SELECT * FROM notes WHERE event_id=?", (record["event_id"],)).fetchone())
            if any(row[k] != record[k] for k in FIELDS):
                raise ValueError("This event ID is already associated with a different entry.")
        return row


class Handler(BaseHTTPRequestHandler):
    def send_body(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def reply(self, status, obj):
        self.send_body(status, json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            return self.send_body(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if url.path != "/api/notes":
            return self.reply(404, {"error": "Path not found."})
        try:
            run = parse_qs(url.query).get("run", ["R-17"])[0]
            self.reply(200, self.server.store.entries(run))
        except ValueError as error:
            self.reply(400, {"error": str(error)})
        except sqlite3.Error:
            self.reply(503, {"error": "Could not open the notebook."})

    def do_POST(self):
        if self.path != "/api/notes":
            return self.reply(404, {"error": "Path not found."})
        if self.headers.get_content_type() != "application/json":
            return self.reply(415, {"error": "Expected a JSON request."})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 1 <= size <= 32768:
                raise ValueError("Check the request length.")
            row = self.server.store.save(json.loads(self.rfile.read(size)))
        except ValueError as error:
            return self.reply(400, {"error": str(error)})
        except sqlite3.Error:
            return self.reply(503, {"error": "Could not save the entry. Try again."})
        self.reply(200, row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8726)
    parser.add_argument("--db", type=Path, default=DB)
    args = parser.parse_args()
    args.db.parent.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.store = Store(args.db)
    print(f"http://127.0.0.1:{args.port}/", flush=True)
    server.serve_forever()
