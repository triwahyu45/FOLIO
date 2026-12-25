#!/usr/bin/env python3
"""
trace_svg.py — Deterministic raster-to-SVG logo & icon vector tracer.

Converts flat/multi-color raster images (PNG/JPG/WebP) into clean, layered,
hole-preserving SVG paths without AI hallucination. Uses Pillow, NumPy, and
OpenCV (all optional dependencies checked cleanly at runtime).
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def _require_deps():
    try:
        import cv2  # type: ignore
        import numpy as np  # type: ignore
        from PIL import Image  # type: ignore
    except ImportError as exc:
        raise RuntimeError(
            f"Missing dependency ({exc.name}). Install with: pip install pillow numpy opencv-python"
        ) from exc
    return cv2, np, Image


def _rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return f"#{int(rgb[0]):02X}{int(rgb[1]):02X}{int(rgb[2]):02X}"


def _color_distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def _load_rgb(img_path: Path, cv2, np, Image, upscale: int):
    with Image.open(img_path) as im:
        im = im.convert("RGBA")
        w, h = im.size
        rgba = np.array(im, dtype=np.uint8)
    alpha = rgba[:, :, 3:4].astype(np.float32) / 255.0
    rgb = rgba[:, :, :3].astype(np.float32)
    # Composite transparent pixels onto white cleanly to avoid dark halos
    comp = np.clip(rgb * alpha + 255.0 * (1.0 - alpha), 0, 255).astype(np.uint8)
    alpha_mask = (rgba[:, :, 3] >= 24)
    if upscale > 1:
        comp = cv2.resize(comp, (w * upscale, h * upscale), interpolation=cv2.INTER_CUBIC)
        alpha_mask = cv2.resize(
            alpha_mask.astype(np.uint8) * 255,
            (w * upscale, h * upscale),
            interpolation=cv2.INTER_NEAREST,
        ) >= 128
    return comp, alpha_mask, (w, h)


def _detect_corner_bg(rgb, np) -> tuple[int, int, int]:
    h, w, _ = rgb.shape
    pad = max(1, min(h, w) // 40)
    corners = np.concatenate(
        [
            rgb[:pad, :pad].reshape(-1, 3),
            rgb[:pad, w - pad :].reshape(-1, 3),
            rgb[h - pad :, :pad].reshape(-1, 3),
            rgb[h - pad :, w - pad :].reshape(-1, 3),
        ],
        axis=0,
    )
    med = np.median(corners, axis=0)
    return (int(med[0]), int(med[1]), int(med[2]))


def _contours_to_compound_d(contours, hierarchy, cv2, min_area: float, epsilon: float, scale: float) -> tuple[str, int]:
    if not contours or hierarchy is None:
        return "", 0
    hier = hierarchy[0]
    parts: list[str] = []
    kept = 0
    for idx, cnt in enumerate(contours):
        parent = int(hier[idx][3])
        if parent != -1:
            continue
        outer_area = float(cv2.contourArea(cnt))
        if outer_area < min_area:
            continue
        loops = [cnt]
        child = int(hier[idx][2])
        while child != -1:
            if float(cv2.contourArea(contours[child])) >= max(4.0, min_area * 0.35):
                loops.append(contours[child])
            child = int(hier[child][0])
        subpaths: list[str] = []
        for loop in loops:
            approx = cv2.approxPolyDP(loop, epsilon, True)
            if len(approx) < 3:
                continue
            pts = [(float(p[0][0]) / scale, float(p[0][1]) / scale) for p in approx]
            cmd = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"]
            for x, y in pts[1:]:
                cmd.append(f"L{x:.2f},{y:.2f}")
            cmd.append("Z")
            subpaths.append("".join(cmd))
        if subpaths:
            parts.append(" ".join(subpaths))
            kept += 1
    return " ".join(parts), kept


def trace_image(
    input_path: Path,
    output_path: Path,
    *,
    mode: str = "color",
    colors: int = 4,
    threshold: int = 160,
    min_area: float = 24.0,
    epsilon: float = 1.2,
    upscale: int = 1,
    keep_bg: bool = False,
    bg_tolerance: float = 28.0,
) -> dict:
    cv2, np, Image = _require_deps()
    if not input_path.is_file():
        raise FileNotFoundError(f"Input image not found: {input_path}")
    if colors < 1:
        raise ValueError("--colors must be >= 1")
    if upscale < 1 or upscale > 4:
        raise ValueError("--upscale must be between 1 and 4")

    rgb, alpha_mask, (orig_w, orig_h) = _load_rgb(input_path, cv2, np, Image, upscale)
    scale = float(upscale)
    scaled_min_area = min_area * (scale * scale)
    scaled_epsilon = epsilon * scale
    layers: list[tuple[str, str, int]] = []  # (hex, path_d, region_count)

    if mode == "mono":
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        mask = ((gray < threshold) & alpha_mask).astype(np.uint8) * 255
        contours, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        d, count = _contours_to_compound_d(contours, hier, cv2, scaled_min_area, scaled_epsilon, scale)
        if d:
            layers.append(("#111111", d, count))
    else:
        bg_rgb = _detect_corner_bg(rgb, np)
        fg_pixels = rgb[alpha_mask]
        if fg_pixels.size == 0:
            raise ValueError("Input image contains no visible opaque pixels.")
        k = max(1, min(colors + (0 if keep_bg else 1), len(fg_pixels)))
        sample = fg_pixels
        if len(sample) > 40000:
            rng = np.random.default_rng(42)
            idx = rng.choice(len(sample), size=40000, replace=False)
            sample = sample[idx]
        cv2.setRNGSeed(42)
        criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 25, 0.5)
        _, _, centers = cv2.kmeans(
            sample.astype(np.float32),
            k,
            None,
            criteria,
            4,
            cv2.KMEANS_PP_CENTERS,
        )
        centers_u8 = np.clip(np.round(centers), 0, 255).astype(np.uint8)
        # Assign every pixel to nearest centroid
        flat = rgb.reshape(-1, 3).astype(np.float32)
        dists = np.linalg.norm(flat[:, None, :] - centers[None, :, :], axis=2)
        labels = np.argmin(dists, axis=1).reshape(rgb.shape[:2])

        # Order back-to-front by total mask area (largest silhouette first)
        order = sorted(range(k), key=lambda ci: int(np.sum((labels == ci) & alpha_mask)), reverse=True)
        for ci in order:
            c_rgb = (int(centers_u8[ci][0]), int(centers_u8[ci][1]), int(centers_u8[ci][2]))
            if not keep_bg and _color_distance(c_rgb, bg_rgb) <= bg_tolerance:
                continue
            mask = ((labels == ci) & alpha_mask).astype(np.uint8) * 255
            # Light morphological close/open removes 1px ringing without blunting corners
            kernel = np.ones((2, 2), dtype=np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            contours, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
            d, count = _contours_to_compound_d(contours, hier, cv2, scaled_min_area, scaled_epsilon, scale)
            if d:
                layers.append((_rgb_to_hex(c_rgb), d, count))

    ET.register_namespace("", "http://www.w3.org/2000/svg")
    svg = ET.Element(
        "svg",
        {
            "xmlns": "http://www.w3.org/2000/svg",
            "viewBox": f"0 0 {orig_w} {orig_h}",
            "width": str(orig_w),
            "height": str(orig_h),
        },
    )
    if keep_bg:
        bg_hex = _rgb_to_hex(_detect_corner_bg(rgb, np))
        ET.SubElement(svg, "rect", {"width": str(orig_w), "height": str(orig_h), "fill": bg_hex})

    total_regions = 0
    color_list: list[str] = []
    for hex_color, d, count in layers:
        grp = ET.SubElement(
            svg,
            "g",
            {"id": f"color-{hex_color[1:]}", "data-hex": hex_color},
        )
        ET.SubElement(
            grp,
            "path",
            {"d": d, "fill": hex_color, "fill-rule": "evenodd"},
        )
        total_regions += count
        color_list.append(hex_color)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    xml_bytes = ET.tostring(svg, encoding="utf-8", xml_declaration=True)
    output_path.write_bytes(xml_bytes)

    return {
        "input": str(input_path),
        "output": str(output_path),
        "mode": mode,
        "view_box": f"0 0 {orig_w} {orig_h}",
        "layer_count": len(layers),
        "region_count": total_regions,
        "colors": color_list,
        "bytes": len(xml_bytes),
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="trace_svg.py",
        description="Deterministic raster-to-SVG logo & icon tracer (zero AI hallucination, hole-preserving).",
    )
    p.add_argument("input", type=Path, help="Input raster image (PNG/JPG/WebP)")
    p.add_argument("output", type=Path, help="Output SVG file path")
    p.add_argument("--mode", choices=["color", "mono"], default="color", help="Tracing mode (default: color)")
    p.add_argument("--colors", type=int, default=4, help="Foreground color layers in color mode (default: 4)")
    p.add_argument("--threshold", type=int, default=160, help="Grayscale threshold 0-255 for mono mode (default: 160)")
    p.add_argument("--min-area", type=float, default=24.0, help="Ignore tiny noise regions below this px^2 area")
    p.add_argument("--epsilon", type=float, default=1.2, help="approxPolyDP simplification tolerance in pixels")
    p.add_argument("--upscale", type=int, default=1, help="Pre-trace cubic upscale factor 1-4 (default: 1)")
    p.add_argument("--bg-tolerance", type=float, default=28.0, help="RGB distance to drop corner background color")
    p.add_argument("--keep-bg", action="store_true", help="Keep background color layer and backdrop rect")
    p.add_argument("--json", action="store_true", help="Emit JSON summary to stdout")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        stats = trace_image(
            args.input,
            args.output,
            mode=args.mode,
            colors=args.colors,
            threshold=args.threshold,
            min_area=args.min_area,
            epsilon=args.epsilon,
            upscale=args.upscale,
            keep_bg=args.keep_bg,
            bg_tolerance=args.bg_tolerance,
        )
    except Exception as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"ok": True, **stats}, indent=2))
    else:
        print(
            f"Traced {stats['output']} | viewBox={stats['view_box']} | "
            f"layers={stats['layer_count']} | regions={stats['region_count']} | "
            f"colors={','.join(stats['colors'])}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
