# From a webcam frame to a spell

| Stage | Section | Input and output | Purpose |
|---|---|---|---|
| Capture and mirror | Basic image operations | Camera frame to mirrored BGR image | Make the on-screen wand follow the player's movement |
| Gaussian filtering | 1 | BGR to smoothed BGR | Reduce isolated color noise |
| Split and subtract | 1 | Three channels to two dominance maps | Suppress neutral colors such as white |
| Global threshold | 4 | Dominance values to binary masks | Isolate red and blue separately |
| Opening then closing | 2 | Binary masks to cleaned masks | Remove flecks and close small gaps |
| Eight-connected labels | 3 | Masks to component IDs | Separate touching-by-corner pixels from other regions |
| Pixel counting and averaging | 1 and 3 | Component coordinates to a center | Track a marker without pretrained models |
| Stroke reconstruction | Basic drawing | Ordered points to binary canvas | Compare different drawing sizes |
| Closing and flood fill | 2 and 3 | Nearly closed loops to filled interiors | Count enclosed regions and measure shape |
| Contour and convex hull | Section examples | Filled region to external boundary and enclosing convex polygon | Measure compactness and concavity |
| Freeman code | Chain code exercise | Adjacent boundary points to compass steps | Estimate perimeter and dominant direction |

The tracker scores candidates using area divided by 1 + (distance / 55) squared. This favors nearby candidates. Labels can change between frames. The first frame chooses the largest plausible component. Only components between the area minimum and 12% of the image are considered. A very large colored item can still distract the tracker.

F3 and Tab follow the stages across three views. The left column group is red and the right group blue. Page two overlays orange raw points, white smoothed positions and a green center. Page three outlines the contour in green and the hull in blue. Draw a fresh gesture in the lab to populate it.
