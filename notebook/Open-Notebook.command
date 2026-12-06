#!/bin/zsh
cd -- "${0:A:h}" || exit 1
url='http://127.0.0.1:8726/'
if curl -fsS "${url}api/notes?run=R-17" >/dev/null; then
  open "$url"
  exit $?
fi
python3 server.py &
notebook_pid=$!
trap 'kill "$notebook_pid" 2>/dev/null' EXIT
for attempt in {1..30}; do
  if ! kill -0 "$notebook_pid" 2>/dev/null; then exit 1; fi
  if curl -fsS "${url}api/notes?run=R-17" >/dev/null 2>&1; then
    open "$url"
    break
  fi
  sleep 0.1
done
wait "$notebook_pid"
