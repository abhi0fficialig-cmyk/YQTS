"""Remove the small sparkle watermark from the bottom-right of 1376x768 AI images.

Usage:  python tools/remove_watermark.py <input.jpg> <output.jpg>

The sparkle sits at the same place on every image (around x=1278, y=670 at
1376x768). It is painted over with OpenCV inpainting using a tight star-shaped
mask, so the surrounding photo is left untouched.
"""
import sys

import cv2
import numpy as np

CX, CY, R_OUT, R_IN = 1278, 670, 28, 12


def star_mask(shape, sx=1.0, sy=1.0):
    pts = []
    for k in range(8):
        a = np.pi / 2 * (k // 2) + (np.pi / 4 if k % 2 else 0)
        r = R_OUT if k % 2 == 0 else R_IN
        pts.append((CX * sx + r * sx * np.cos(a), CY * sy - r * sy * np.sin(a)))
    m = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    return cv2.dilate(m, np.ones((9, 9), np.uint8))


def main(src, dst):
    img = cv2.imdecode(np.fromfile(src, np.uint8), cv2.IMREAD_COLOR)  # works with unicode paths
    if img is None:
        sys.exit(f"cannot read {src}")
    h, w = img.shape[:2]
    mask = star_mask(img.shape, w / 1376, h / 768)
    out = cv2.inpaint(img, mask, 4, cv2.INPAINT_NS)
    ok, buf = cv2.imencode('.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 88])
    buf.tofile(dst)
    print("saved", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
