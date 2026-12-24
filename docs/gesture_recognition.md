# Gesture rules

Each marker has its own state. IDLE keeps five recent centers. Movement of eight pixels starts DRAWING. Points at least four pixels apart extend it. Holding still for 0.35 s or reaching three seconds ends a stroke. FINISHED and RECOGNIZING are synchronous transitions. A 0.22 s COOLDOWN prevents immediate repeats. Losing the tip for longer than 0.23 s resets the path.

A candidate needs at least 12 samples, a long side of at least 45 pixels and a short side of at least 12. Closure at most 0.24 allows a line from finish to start, closing and flood fill. Open zigzags remain open. The raw, stroke, filled and annotated versions are kept for the last recognition.

Closed gestures require one hole before filling and solidity of at least 0.78. Three corners with circularity between 0.35 and 0.76 produce Fireball. At most one corner, circularity at least 0.77 and aspect between 0.66 and 1.52 produce Shield. Lightning requires two to four turning points, more than 125 normalized pixels of net vertical travel, and alternating horizontal steps larger than 24 pixels without much vertical backtracking.

Other paths are rejected. These rules describe the geometry of the input and do not provide probability estimates. Slow repositioning can create an unwanted stroke. Pause after moving to your starting point. Change recording parameters in data/settings.json. Detailed corner and shape rules are in vision/features.py and vision/recognition.py.
