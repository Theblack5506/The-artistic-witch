# Gesture rules

Each marker has its own state. IDLE remembers the starting center so slow movement accumulates. Movement of eight pixels starts DRAWING. Points at least four pixels apart extend it. Holding still for 0.5 s within eight pixels of the last movement anchor or reaching five seconds ends a stroke. FINISHED and RECOGNIZING are synchronous transitions. A 0.22 s COOLDOWN prevents immediate repeats. Losing the tip for longer than 0.36 s submits the recorded path once. If classification fails, a near-closed loop after a short approach movement gets a second pass.

A candidate needs at least 7 samples, a long side of at least 45 pixels and a short side of at least 12. An endpoint gap up to 36% of the bounding box diagonal allows a line from finish to start, closing and flood fill. Open zigzags remain open. The raw, stroke, filled and annotated versions are kept for the last recognition.

The recognizer smooths and simplifies the path before measuring it. Closed gestures need one hole and solidity of at least 0.76. Fireball requires the convex hull to cover over 79% of its enclosing triangle and circularity above 0.30. Shield requires a rounded hull, circularity of at least 0.64 and an aspect ratio between 0.52 and 1.92. Lightning needs two to four alternating turns with sustained vertical travel. All distances for zigzag classification scale with the drawing.

Other paths are rejected. These rules describe the geometry of the input and do not provide probability estimates. Slow repositioning can create an unwanted stroke. Pause after moving to your starting point. Change recording parameters in data/settings.json. Detailed corner and shape rules are in vision/features.py and vision/recognition.py.
