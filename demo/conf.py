import sys, os
sys.path.insert(0, os.path.abspath(".."))

project = "Blue Nebula"
copyright = "2026, Colin Alston"
release = "0.1.0"

extensions = []
master_doc = "index"
html_theme = "blue_nebula"
html_theme_path = [".."]
exclude_patterns = ["_build"]
