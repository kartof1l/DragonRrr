# DragonRrr 1.2

ДРАКОНЧИК РРР — Распакуй папку целиком и запусти DragonRrr.exe

## What's new

- Removed the debug overlay that could cover the game interface (it was a false-positive boot check).
- Victory plays `assets/win.mp3`; a generated `win.wav` fanfare is used when the file is absent.
- Every rescued friend now speaks, including the girl (`free_girl.mp3` or `girl.mp3`).
- Sound cabinet lists every role with a test button and a re-read button.
- Victory confetti, and a guard that prevents a level from being skipped.
- Launcher panel shows the build version.

## Install

1. Download `DragonRrr-1.2-portable.zip`.
2. Unzip the whole folder (do not move the exe out of it).
3. Run `DragonRrr.exe` - the game opens in your browser by itself.
4. Keep the small launcher window open while playing.

No Python, no internet, no administrator rights. Microphone required.

## Controls

| Action | Input |
| --- | --- |
| Fire breath | hold left mouse on the scene, hold `R`, or roll `Rrrrr` into the mic |
| Say the word | `Space` (hold = push-to-talk, tap = toggle) or the pink button |
| Therapist confirm | manual button |
| Mute everything | speaker button, top right |

Unsigned build: Windows SmartScreen -> More info -> Run anyway. Source is in this repo.
