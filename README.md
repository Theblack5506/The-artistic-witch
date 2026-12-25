# The artistic witch

![A neon fireball meets a shield in The artistic witch](check.png)

A local two-player duel for one laptop webcam. Hold up a red marker for Ember or a blue one for Tide. Both players can move at once. The game runs offline and keeps camera frames in memory only.

## Start on Windows

Open PowerShell in the project folder containing main.py. With the dependencies installed, run `python main.py`. For a fresh environment with Python 3.11, use the following commands.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Python 3.13 also works in the development environment. A double click on Start.cmd uses the local virtual environment if present, otherwise the default Python installation.

## First match

1. Use Up, Down and Enter. Open Calibration under the lighting you will use for the demonstration. Hold matte red and blue caps at the ends of pencils. Avoid matching clothes and brightly colored objects behind you.
2. The left mask should show the red tip in white. The right mask should show the blue tip. Select a setting with Up/Down and adjust with Left/Right. Raise a color threshold to suppress background objects or lower it if the tip disappears. Reduce minimum area if a small tip disappears. Increasing smoothing reduces jitter and rounds corners. Enter saves, Esc discards.
3. Choose Training. Hold still at the starting point, draw a large shape in roughly one to two seconds, then hold the tip still for at least 0.5 s. Allow the gesture to finish before moving again. Finish circles and triangles near the starting point. Small gaps are fine. Trace the zigzag down like a wide Z with slanting strokes.
4. Choose Play for a best-of-three match. Each player starts with 100 HP and 100 MP. Mana regenerates at 8 per second. After 60 seconds the higher HP wins. Ties replay the round. Enter continues after a round.

| Spell | Gesture | P1 / P2 keys | Effect | Mana | Cooldown |
|---|---|---|---|---|---|
| Fireball | Triangle | Q / I | 25 damage | 20 | 1.5 s |
| Shield | Circle | W / O | Block for 2 s | 25 | 4 s |
| Lightning | Open zigzag | E / P | Fast 18 damage | 15 | 2 s |

F2 selects keyboard controls. Press it on the main menu before Play to start without opening the camera. If you switch during camera play, the preview stays visible. Return to the main menu to release the camera. F1 opens the spellbook. F3 during play pauses combat for the vision lab. Draw in the lab and use Tab to cycle pages. F4 opens calibration and retries the camera. F5 toggles reduced effects. F11 toggles fullscreen. R restarts a round. Esc pauses or returns.

## Troubleshooting

If the camera fails, close other camera apps, check Windows camera permissions and try F4. The game uses camera index 0. Use F2 for keyboard play. If the camera stops delivering frames, the camera-mode round clock pauses. F3 shows centroids, area, direction codes and rejected drawing measurements. A low frame rate can produce too few samples. Draw more slowly or enable F5. Recognition is sensitive to lighting, crossing markers, blur, clothing colors and extra movements. The three supported gestures use simple rules. No models, network services or video assets are required.

Run `python -B -m unittest discover -v` from this folder to check synthetic inputs and gameplay. No hardware is required by the tests. See [vision](docs/computer_vision.md), [math](docs/mathematics.md), [recognition](docs/gesture_recognition.md) and [architecture](docs/architecture.md).
