# Lab Handoff · 안경으로 남기는 실험노트

**Where did I leave off?** A lab researcher puts down a wet sample. The next person needs to know what was observed, what remains uncertain, and what to do next. Built at **Agora × Rokid Physical AI Hackathon Korea 2026**, Seoul.

[![Seven scenes from the live Lab Handoff demo: sample X, the wearer, a saved memo, and the next action](docs/assets/showreel.gif)](https://kakyungkim.github.io/physical-ai-lab-notebook/)

**[▶ Watch the one-minute showreel · 소리와 함께 재생](https://kakyungkim.github.io/physical-ai-lab-notebook/)** · [Download MP4](https://raw.githubusercontent.com/kakyungkim/physical-ai-lab-notebook/main/docs/assets/lab-handoff.mp4) · [Glasses agent source](glasses/)

## What happened at the bench

| Time in film | Field evidence | What it establishes |
|---|---|---|
| 0:00–0:16 | A paper towel marked A, B and unknown X | A colleague prepared the blind sample. The researcher needed to describe it while holding the wet towel. |
| 0:16–0:32 | Glasses-context photo, Hi Rokid assistant reply and researcher footage | Three dots were visible. The ink pattern did not reliably identify the pen. |
| 0:32–0:51 | 14:59 phone memo and local R-18 notebook | A human copied the observation; the reviewer could read it alongside the separately entered answer key, X = B. |
| 0:51–1:00 | 15:40 R-19 memo and actual follow-up | In the same conversation, Hi Rokid distinguished **done: label check** from **next: attach the result photo**. R-19 was not transcribed exactly. |

현장에서 X를 맞히지 못한 결과도 그대로 남겼습니다. 노트북에서는 실험 당시 관찰과 나중에 확인한 정답을 따로 저장합니다. 중단 후 재개 시험에서는 같은 대화에서 완료한 일과 남은 일을 다시 물었습니다.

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
