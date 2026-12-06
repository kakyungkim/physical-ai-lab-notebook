# Lab Handoff
A hands-free lab observation and handoff prototype for Physical AI Hackathon Korea 2026. The local notebook keeps what a researcher observed separate from a later answer key. An optional Rokid AIUI checklist guides the wearer through inspecting a shared kit.

## Run the notebook
Requires Python 3.8+ with SQLite. From the checkout run `python3 notebook/server.py`, then open http://127.0.0.1:8726/ on the same computer. On macOS you can also double-click `notebook/Open-Notebook.command`. Enter a sample X observation, save it and open the reviewer view. Print a per-run report using the print/PDF button. The local database persists across restarts. Run `python3 -m unittest discover -s notebook` to check persistence, retries and write failures.

## Try the glasses project
Import the `glasses/` directory (the one containing app.json) in Rokid AIUI Studio. Set the agent name to **Lab Handoff**, preview, then select Device Debug / Repackage and Save. In Hi Rokid, update glasses resources under Settings → Developer Options → AIUI, then bind an AI shortcut to the agent. Try the three manual checklist screens: Inspect, Compare, Hand off. The official SDK scaffolding convention and firmware-specific packaging steps are documented in the [Rokid quickstart](https://open.rokid.com/aiui/guide/quickstart/quickstart?lang=en-US&version=latest) and [device guide](https://open.rokid.com/aiui/guide/debug/real_device_debug?lang=en-US&version=latest).

## What was demonstrated
In an on-site blind ink comparison, the sample could not be identified visually. The built-in Hi Rokid assistant described a photo and saved a memo. A human transferred that memo to the local notebook. A separate entry records the later answer key. A second trial with markers produced a conditional response. The optional custom agent displays a wearer-operated checklist. Live Agora transport, automatic transcription into the notebook, and automatic item verification are not implemented. No keys, account data or participant recordings are required to run this code.
