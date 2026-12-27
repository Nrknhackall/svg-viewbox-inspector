"""Inspect SVG root viewBox and intrinsic dimensions without rendering."""
from __future__ import annotations
import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def inspect(source: str) -> dict[str, object]:
    root = ET.fromstring(source)
    tag = root.tag.rsplit("}", 1)[-1]
    if tag != "svg": raise ValueError("document root is not an SVG element")
    raw = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    view_box = None
    if raw is not None:
        try: values = [float(part) for part in raw.replace(",", " ").split()]
        except ValueError as exc: raise ValueError("viewBox must contain four numbers") from exc
        if len(values) != 4: raise ValueError("viewBox must contain four numbers")
        if not all(math.isfinite(value) for value in values): raise ValueError("viewBox numbers must be finite")
        if values[2] <= 0 or values[3] <= 0: raise ValueError("viewBox width and height must be positive")
        aspect_ratio = values[2] / values[3]
        if not math.isfinite(aspect_ratio) or aspect_ratio <= 0:
            raise ValueError("viewBox aspect ratio must be finite and positive")
        view_box = {"minX": values[0], "minY": values[1], "width": values[2], "height": values[3], "aspectRatio": aspect_ratio}
    return {"viewBox": view_box, "width": root.attrib.get("width"), "height": root.attrib.get("height"), "hasViewBox": view_box is not None}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect an SVG's viewBox and intrinsic dimensions.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args(argv)
    try:
        result = inspect(args.input.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, ET.ParseError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    print(json.dumps({"file": str(args.input), **result}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__": raise SystemExit(main())
