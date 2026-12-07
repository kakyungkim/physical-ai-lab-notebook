# Lab Handoff · A lab notebook for the next researcher

**Where did I leave off?** A lab researcher puts down a wet sample. The next person needs to know what was observed, what remains uncertain, and what to do next. Built at **Agora × Rokid Physical AI Hackathon Korea 2026**, Seoul.

[![Lab Handoff in one minute: the ink trial, smart glasses, marker check and notebook handoff](docs/assets/showreel.gif)](https://kakyungkim.github.io/physical-ai-lab-notebook/)

**[▶ Watch the one-minute showreel](https://kakyungkim.github.io/physical-ai-lab-notebook/)** · [Open the field notebook](https://kakyungkim.github.io/physical-ai-lab-notebook/notebook/) · [Download MP4](https://raw.githubusercontent.com/kakyungkim/physical-ai-lab-notebook/main/docs/assets/lab-handoff-60s.mp4) · [Glasses agent source](glasses/)

**[Korean study presentation and field video](https://kakyungkim.github.io/physical-ai-lab-notebook/study/)** · [Read the original Korean notebook entries](https://kakyungkim.github.io/physical-ai-lab-notebook/study/notebook.html). The study edition pairs the device evidence with each handoff record and labels the marker-return exercise as a retrospective supplement.

## Why we built Lab Handoff

A colleague walks up to a wet sample. Can they finish the run without calling the researcher who started it? A label identifies the sample. It rarely says what anyone actually saw or which step is still open.

We ran into that gap on site. One ink mark spread in an early trial. When we repeated it, the pattern varied. The researcher recorded three visible dots and an inconclusive result. Later, a colleague supplied the answer key. The notebook keeps those two entries separate so someone picking up the run can see when the answer became known.

In a second test, we interrupted a task and asked the glasses assistant where to resume. Its same-conversation reply recovered both pieces of the handoff: **label checked; attach the result photo next**. The app misheard the run ID, R-19. [Watch the R-19 task recap at 0:36](https://kakyungkim.github.io/physical-ai-lab-notebook/assets/lab-handoff-60s.mp4#t=36).

<table>
<tr><td align="center"><img src="docs/assets/Raccoon.png" width="95" alt="Raccoon preparing sample X"><br>Prepare the sample</td><td align="center"><img src="docs/assets/Otter.png" width="95" alt="Otter observing through smart glasses"><br>Record the observation</td><td align="center"><img src="docs/assets/Penguin.png" width="95" alt="Penguin reviewing the notebook"><br>Pick up the next task</td></tr>
</table>

## What happened at the bench

| Time in film | Field evidence | What it establishes |
|---|---|---|
| 0:00–0:10 | The three handoff roles and the glasses | A sample preparer, an observer and a colleague who will resume the work. |
| 0:10–0:22 | Ink marks thirty seconds apart, then the wearer’s blind observation | Only the left mark spread in the early trial. The repeat did not identify X. |
| 0:22–0:30 | R-18 memo and notebook | The observer manually transcribed the observation and added the answer key separately. |
| 0:30–0:41 | Marker kit and R-19 task recap | The return answer was conditional. In a separate task the agent recalled the pending result photo. |
| 0:41–1:00 | Changed request, R-20 handoff and closing | The red-only request remained unresolved. The next researcher was asked to check inside the cup. |

In the first trial one ink mark spread upward. Later trials gave inconsistent results, so the researcher recorded sample X as inconclusive. A colleague supplied the answer key afterward.

## When the request changed

At 16:10 the researcher changed a kit request from a black marker to **only the red marker in the cup**. Hi Rokid showed the revised instruction in a memo card. Its judgments of later photos conflicted. At 16:21 the researcher requested a handoff note. The assistant replied with the revised request, the unresolved result and a concrete task for the next researcher: **check inside the cup**. The spoken run ID was transcribed incorrectly. The final screenshot shows the reply in chat. Persistence of that final note was not verified.

[View the 4:21 p.m. KST handoff reply (screenshot)](docs/assets/r20-handoff.jpg) · [Watch the R-20 handoff at 0:47](https://kakyungkim.github.io/physical-ai-lab-notebook/assets/lab-handoff-60s.mp4#t=47)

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
