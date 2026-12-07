# Lab Handoff · A lab notebook for the next researcher

**Where did I leave off?** A lab researcher puts down a wet sample. The next person needs to know what was observed, what remains uncertain, and what to do next. Built at **Agora × Rokid Physical AI Hackathon Korea 2026**, Seoul.

[![Seven scenes from the live Lab Handoff demo: sample X, the wearer, a saved memo, and the next action](docs/assets/showreel.gif)](https://kakyungkim.github.io/physical-ai-lab-notebook/)

**[▶ Watch the one-minute showreel](https://kakyungkim.github.io/physical-ai-lab-notebook/)** · [Open the field notebook](https://kakyungkim.github.io/physical-ai-lab-notebook/notebook/) · [Download MP4](https://raw.githubusercontent.com/kakyungkim/physical-ai-lab-notebook/main/docs/assets/lab-handoff.mp4) · [Glasses agent source](glasses/)

**[Korean study presentation and field video](https://kakyungkim.github.io/physical-ai-lab-notebook/study/)** · [Read the original Korean notebook entries](https://kakyungkim.github.io/physical-ai-lab-notebook/study/notebook.html). The study edition pairs the device evidence with each handoff record and labels the marker-return exercise as a retrospective supplement.

## Why we built Lab Handoff

A colleague walks up to a wet sample. Can they finish the run without calling the researcher who started it? A label identifies the sample. It rarely says what anyone actually saw or which step is still open.

We ran into that gap on site. One ink mark spread in an early trial. When we repeated it, the pattern varied. The researcher recorded three visible dots and an inconclusive result. Later, a colleague supplied the answer key. The notebook keeps those two entries separate so someone picking up the run can see when the answer became known.

In a second test, we interrupted a task and asked the glasses assistant where to resume. Its same-conversation reply recovered both pieces of the handoff: **label checked; attach the result photo next**. The run ID was transcribed imprecisely. [Jump to the recorded reply at 0:51](https://kakyungkim.github.io/physical-ai-lab-notebook/assets/lab-handoff.mp4#t=51).

<table>
<tr><td align="center"><img src="docs/assets/Raccoon.png" width="95" alt="Raccoon preparing sample X"><br>Prepare the sample</td><td align="center"><img src="docs/assets/Otter.png" width="95" alt="Otter observing through smart glasses"><br>Record the observation</td><td align="center"><img src="docs/assets/Penguin.png" width="95" alt="Penguin reviewing the notebook"><br>Pick up the next task</td></tr>
</table>

## What happened at the bench

| Time in film | Field evidence | What it establishes |
|---|---|---|
| 0:00–0:16 | A paper towel marked A, B and unknown X | A colleague prepared the blind sample. The researcher needed to describe it while holding the wet towel. |
| 0:16–0:32 | Glasses-context photo, Hi Rokid assistant reply and researcher footage | Three dots were visible. The ink pattern did not reliably identify the pen. |
| 0:32–0:51 | 14:59 phone memo and local R-18 notebook | The researcher copied the observation. A reviewer could read it alongside the separately entered answer key, X = B. |
| 0:51–1:00 | 15:40 R-19 memo and actual follow-up | In the same conversation, Hi Rokid distinguished **done: label check** from **next: attach the result photo**. R-19 was not transcribed exactly. |

In the first trial one ink mark spread upward. Later trials gave inconsistent results, so the researcher recorded sample X as inconclusive. A colleague supplied the answer key afterward.

## After filming: the request changed

At 16:10 the researcher changed a kit request from a black marker to **only the red marker in the cup**. Hi Rokid showed the revised instruction in a memo card. Its judgments of later photos conflicted. At 16:21 the researcher requested a handoff note. The assistant replied with the revised request, the unresolved result and a concrete task for the next researcher: **check inside the cup**. The spoken run ID was transcribed incorrectly. The final screenshot shows the reply in chat. Persistence of that final note was not verified.

[See the cropped 16:21 reply](docs/assets/r20-handoff.jpg)

## How the handoff works

```mermaid
flowchart LR
    A["Researcher and sample"] --> B["Hi Rokid · photo and memo"]
    B -->|"Human copies observation"| C["Local notebook · Python + SQLite"]
    C --> D["Reviewer view and PDF"]
    B -->|"Same conversation"| E["Recall completed and next actions"]
```

The built-in Hi Rokid assistant provided the on-site photo response and memo. The repository implements the local notebook and a separate wearer-operated Rokid checklist. The checklist displays **Inspect → Compare → Hand off**. Direct Agora transport and automatic glasses-to-notebook transcription were not verified in this prototype.

## Run the notebook
Requires Python 3.8+ with SQLite. From the checkout run `python3 notebook/server.py`, then open http://127.0.0.1:8726/ on the same computer. On macOS you can also double-click `notebook/Open-Notebook.command`. Enter a sample X observation, save it and open the reviewer view. Print a per-run report using the print/PDF button. The local database persists across restarts. Run `python3 -m unittest discover -s notebook` to check persistence, retries and write failures.

## Try the glasses project
Import the `glasses/` directory (the one containing app.json) in Rokid AIUI Studio. Set the agent name to **Lab Handoff**, preview, then select Device Debug / Repackage and Save. In Hi Rokid, update glasses resources under Settings → Developer Options → AIUI, then bind an AI shortcut to the agent. Try the three manual checklist screens: Inspect, Compare, Hand off. The official SDK scaffolding convention and firmware-specific packaging steps are documented in the [Rokid quickstart](https://open.rokid.com/aiui/guide/quickstart/quickstart?lang=en-US&version=latest) and [device guide](https://open.rokid.com/aiui/guide/debug/real_device_debug?lang=en-US&version=latest).
