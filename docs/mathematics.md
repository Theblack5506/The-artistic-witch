# Measurements

Pixel coordinates increase rightward and downward. For each label, collect rows y and columns x with NumPy. The centroid is (sum(x)/N, sum(y)/N). This avoids averaging the background or combining distant components. Average the last three valid centers by default to reduce jitter.

Distance between consecutive points is sqrt(dx² + dy²). Dividing by elapsed time gives speed in pixels per second. The trajectory length is the sum of these distances.

Subtract the center of the bounding box, multiply both axes by 220 / max(width,height), and add 128. This preserves proportions and leaves padding on a 256 square. The resampler interpolates x and y at equal cumulative distances. Closure is the start-to-end distance divided by the original bounding box diagonal.

Freeman directions start east at zero and proceed counterclockwise through northeast, north, northwest, west, southwest, south and southeast. The last boundary pixel connects to the first. Perimeter P adds 1 per axial step and sqrt(2) per diagonal. Long wand movements instead use atan2(-dy,dx) rounded to the nearest eighth of a turn.

For contour area A, circularity is 4πA/P². A drawn circle generally scores below one because its edge is discrete. Solidity divides A by convex hull area. Extent divides A by the estimated stroke bounding rectangle area. The pixel count and contour area differ because contour vertices lie on pixel centers.

Corner strength uses the absolute angle between vectors four samples before and after a point, computed with atan2(cross,dot). Keep strong peaks separated by more than seven samples. The signed polygon sum estimates clockwise orientation for closed paths.
