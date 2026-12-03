"""Sphinx configuration for the CPU and GPU calibration reference."""
import sys
from pathlib import Path
from martinpdes_docs import configure

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
globals().update(configure(
    project="PyOCTCalibration", package="PyOCTCalibration", version="1.3",
    profile="minimal", html_theme_options={"logo": {"image": None}},
))
html_logo = html_favicon = None
autodoc_mock_imports = ["cupy", "cupyx", "src.toolbox.plottings"]
html_static_path = html_static_path[1:]
