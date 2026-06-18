# KoiReader Python Intern Assignment

## Approach

1. Parsed the CVAT XML annotations using Python's `xml.etree.ElementTree`.
2. Stored all visible polygon annotations frame-wise in a dictionary.
3. Read the input video frame-by-frame using OpenCV.
4. Drew object polygons and bounding boxes using assignment-specified colors:

   * Forklift: Blue
   * Forklift Pole: Yellow
   * Fork: Red
   * Pallet: Green
5. Generated an output video with all annotations overlaid.
6. Implemented the smart overlay showing:
   `Forklift 1 Teeth Height: 5-{Row}`

## Shelf Level Logic

The pallet's bottom Y-coordinate was used to estimate shelf height.

Pallet Y range:

* Minimum Y = 328
* Maximum Y = 601

The range was divided into four levels:

* D = Highest shelf
* C = Upper-middle shelf
* B = Lower-middle shelf
* A = Ground level

The row is determined dynamically based on the pallet's vertical position.

## Output

The script generates:

* output_video.mp4

containing all annotations and overlay information.
