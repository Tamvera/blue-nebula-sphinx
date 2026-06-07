# Blue Nebula — Sphinx Theme

A modern dark Sphinx theme with neon blue tones and a splash of green.

## Features

- Deep dark background (`#0a0c10`) with a sticky left sidebar
- Neon blue (`#00aaff`) headings, links, and UI chrome
- Green (`#00e5a0`) accents on strings, h3 headings, and tip admonitions
- Custom Pygments style (`blue_nebula_hl`) tuned for the palette
- Color-coded admonitions: note (blue), tip (green), warning (yellow), danger (red), important (purple)
- Responsive layout — sidebar collapses below 768 px

## Installation

```bash
pip install blue-nebula-sphinx
```

## Usage

In your Sphinx `conf.py`:

```python
html_theme = "blue_nebula"
```

### Options

```python
html_theme_options = {
    "nosidebar": False,       # set True to hide the sidebar
    "navigation_depth": 4,    # how deep the sidebar TOC goes
    "sidebarwidth": 270,      # sidebar width in pixels
    "body_max_width": 900,    # max content width in pixels
}
```

## Building from source

```bash
git clone https://github.com/colinjalston/blue-nebula-sphinx
cd blue-nebula-sphinx
pip install -e .

# Build the demo
python -m sphinx demo/ demo/_build/html
```

## License

MIT — see [LICENSE](LICENSE).
