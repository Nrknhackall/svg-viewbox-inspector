# SVG ViewBox Inspector

Read an SVG file and report its `viewBox` origin, dimensions, aspect ratio, and root width/height attributes. Does not render, modify, or fetch resources. SVG dimensions are preserved as strings so units such as `px` and `%` remain visible. Unrepresentable aspect ratios are rejected so JSON output stays finite.

```powershell
python svg_viewbox_inspector.py icon.svg
```

Requires Python 3.10+; standard library only. Run tests with `python -m unittest discover -s tests -v`.
