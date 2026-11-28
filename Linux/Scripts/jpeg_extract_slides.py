#!/usr/bin/env python3
import argparse
from pathlib import Path

import cv2
import numpy as np


def order_corners(points):
    points = np.asarray(points, dtype=np.float32)
    sums = points.sum(axis=1)
    diffs = np.diff(points, axis=1).ravel()

    return np.array([
        points[np.argmin(sums)],   # top-left
        points[np.argmin(diffs)],  # top-right
        points[np.argmax(sums)],   # bottom-right
        points[np.argmax(diffs)],  # bottom-left
    ], dtype=np.float32)


def find_slide_corners(image):
    height, width = image.shape[:2]
    scale = min(1.0, 1200 / max(height, width))
    small = cv2.resize(image, None, fx=scale, fy=scale) if scale < 1 else image

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(gray, 50, 150)
    edges = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=2)

    contours, _ = cv2.findContours(
        edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE
    )

    for contour in sorted(contours, key=cv2.contourArea, reverse=True)[:30]:
        perimeter = cv2.arcLength(contour, True)
        polygon = cv2.approxPolyDP(contour, 0.02 * perimeter, True)

        if (len(polygon) == 4 and
                cv2.contourArea(polygon) > 0.08 * small.shape[0] * small.shape[1]):
            return order_corners(polygon.reshape(4, 2) / scale)

    return None


def pick_corners(image, window_name):
    """Let the user click TL, TR, BR, BL. Returns full-resolution coordinates."""
    height, width = image.shape[:2]
    scale = min(1.0, 1200 / max(height, width))
    display = cv2.resize(image, None, fx=scale, fy=scale) if scale < 1 else image
    points = []

    def redraw():
        canvas = display.copy()
        labels = ["TL", "TR", "BR", "BL"]
        for i, (x, y) in enumerate(points):
            cv2.circle(canvas, (x, y), 7, (0, 0, 255), -1)
            cv2.putText(canvas, labels[i], (x + 8, y - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        if len(points) > 1:
            cv2.polylines(
                canvas, [np.array(points, dtype=np.int32)],
                False, (0, 255, 0), 2
            )
        cv2.imshow(window_name, canvas)

    def on_mouse(event, x, y, flags, parameter):
        if event == cv2.EVENT_LBUTTONDOWN and len(points) < 4:
            points.append((x, y))
            redraw()

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.setMouseCallback(window_name, on_mouse)
    redraw()

    while True:
        key = cv2.waitKey(20) & 0xFF

        if key in (10, 13) and len(points) == 4:  # Enter
            cv2.destroyWindow(window_name)
            return np.array(points, dtype=np.float32) / scale

        if key in (ord("r"), ord("R")):  # Reset clicks
            points.clear()
            redraw()

        if key == 27:  # Esc
            cv2.destroyWindow(window_name)
            return None


def rectify(image, corners):
    tl, tr, br, bl = corners
    out_width = int(max(np.linalg.norm(br - bl), np.linalg.norm(tr - tl)))
    out_height = int(max(np.linalg.norm(tr - br), np.linalg.norm(tl - bl)))

    destination = np.array([
        [0, 0],
        [out_width - 1, 0],
        [out_width - 1, out_height - 1],
        [0, out_height - 1],
    ], dtype=np.float32)

    transform = cv2.getPerspectiveTransform(corners, destination)
    return cv2.warpPerspective(image, transform, (out_width, out_height))


def main():
    parser = argparse.ArgumentParser(description="Detect and rectify slides in photos.")
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument(
        "--manual",
        action="store_true",
        help="Manually select slide corners for every image.",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    extensions = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp"}

    for path in sorted(args.input_dir.iterdir()):
        if path.suffix.lower() not in extensions:
            continue

        image = cv2.imread(str(path))
        if image is None:
            print(f"Could not read: {path.name}")
            continue

        if args.manual:
            corners = pick_corners(image, f"Select corners: {path.name}")
        else:
            corners = find_slide_corners(image)
            if corners is None:
                print(f"Automatic detection failed: {path.name}")
                corners = pick_corners(image, f"Select corners: {path.name}")

        if corners is None:
            print(f"Skipped: {path.name}")
            continue

        result = rectify(image, corners)
        output_path = args.output_dir / f"{path.stem}.png"
        cv2.imwrite(str(output_path), result)
        print(f"Saved: {output_path}")



if __name__ == "__main__":
    main()
