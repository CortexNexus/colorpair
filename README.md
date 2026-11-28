# colorpair
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/CortexNexus/colorpair/blob/main/notebooks/quickstart.ipynb)

Generate deterministic fill/border color pairs from an integer index, and preview them as an HTML page, an SVG image, or colored swatches right in your terminal.

A `ColorPairSpace` maps every index in a space of `n` entries (for example `2**23`) to a `ColorPair`. The same index always gives the same pair, and each lookup uses constant memory.

Requires Python 3.10 or newer.

## Installation

```bash
pip install colorpair
```

## Quick start

```python
from colorpair import ColorPairSpace

space = ColorPairSpace.from_bits(23)        # a space of 2**23 pairs

pair = space.get_pair(42)                   # ColorPair(index=42, fill="#...", border="#...")
fill, border = space.get_color(42)          # the same pair as a tuple of hex strings

for p in space.iter_pairs([0, 1, 2, 3, 7, 15]):
    print(p.index, p.fill, p.border)

# Show a preview. What happens depends on where you run it (see below).
path = space.show_pairs([0, 1, 2, 3, 7, 15, 42, 128, 512])
if path:
    print("Generated:", path)
```

See `examples/main.py` for a longer example.

## Previewing colors: `show_pairs`

```python
space.show_pairs(indices, *, fmt=None, open_browser=None,
                 output_dir=None, color=None, name="colorpair_demo")
```

It returns the path of the file it wrote, or `None` when it only printed to the terminal.

| `fmt` | Result |
| --- | --- |
| `"auto"` (default) | HTML in your browser on a desktop, inline in a Jupyter/Colab notebook, colored swatches in the terminal when no browser can be opened |
| `"html"` | Writes an HTML page and tries to open it in a browser |
| `"svg"` | Writes an SVG image and tries to open it in a browser |
| `"terminal"` | Prints colored swatches in the terminal (plain text table if the terminal has no color) |
| `"md"` | Writes a Markdown table of hex codes plus a linked `.svg` swatch image |
| `"txt"`, `"csv"`, `"json"` | Writes the pairs as plain text, CSV, or JSON |

Files are written to the **current working directory** unless you pass `output_dir` (or set `output_dir` in `ColorPairConfig`). If a browser can't be opened, colorpair prints the file path and a tip instead of failing.

## Where you run it

### Windows

- `show_pairs(...)` writes `colorpair_demo.html` in the current folder and opens it in your default browser.
- Terminal colors work in Windows Terminal and in recent PowerShell/console windows. If the colors look wrong, use `NO_COLOR=1` to turn them off, or `FORCE_COLOR=3` to force them on.
- PowerShell example of choosing a format for one run:

  ```powershell
  $env:COLORPAIR_FORMAT = "terminal"
  python main.py
  Remove-Item Env:COLORPAIR_FORMAT
  ```

### WSL (Windows Subsystem for Linux), local terminal

- colorpair detects WSL and hands the file to your **Windows** browser, using `wslview` if it is installed, otherwise `explorer.exe`.
- To make browser opening work smoothly, install `wslu`:

  ```bash
  sudo apt install wslu
  ```

- If nothing opens, colorpair prints the file path and this command, which you can run yourself:

  ```bash
  explorer.exe "$(wslpath -w /path/to/colorpair_demo.html)"
  ```

### Remote session over SSH (including WSL reached by SSH)

- colorpair detects an SSH session and does **not** try to open a browser, because it would open on the remote machine's screen, not yours.
- With the default `fmt="auto"`, it prints colored swatches in your terminal. Over SSH, truecolor is sometimes not detected. If the colors look off, try:

  ```bash
  FORCE_COLOR=3 python main.py    # or FORCE_COLOR=2 for 256 colors
  ```

- To look at an HTML or SVG file, create it and copy it to your own computer:

  ```bash
  COLORPAIR_FORMAT=html python main.py
  ```

  ```powershell
  scp user@remote-host:path/to/colorpair_demo.html .
  start .\colorpair_demo.html
  ```

### Linux

- **Desktop (a display is available):** writes the HTML file and opens it with your default browser (via `xdg-open`).
- **Server, container, or no display:** prints colored swatches in the terminal. Use `fmt="html"` or `fmt="svg"` to write a file anyway, then copy it to a machine with a screen.
- Colors are auto-detected from `TERM` and `COLORTERM`. `NO_COLOR` and `FORCE_COLOR` are honored.

Other systems (macOS, BSD, Cygwin, Android with Termux) follow the same rules: open a browser when a graphical session is available, otherwise fall back to the terminal view.

## Settings

Presentation settings (not the color generation itself) can be set at several levels. Later levels override earlier ones:

1. Built-in defaults
2. System-wide file: `/etc/colorpair/config.toml` (Linux) or `%PROGRAMDATA%\colorpair\config.toml` (Windows)
3. User file: `~/.config/colorpair/config.toml` (Linux, or `$XDG_CONFIG_HOME`) or `%APPDATA%\colorpair\config.toml` (Windows)
4. Application file: `colorpair.toml`, or a `[tool.colorpair]` table in `pyproject.toml`, in the current folder or a parent folder
5. Environment variables: `COLORPAIR_FORMAT`, `COLORPAIR_OPEN_BROWSER`, `COLORPAIR_OUTPUT_DIR`, `COLORPAIR_COLOR`
6. Arguments to `show_pairs(...)`

Example `colorpair.toml`:

```toml
format = "auto"          # auto | html | svg | md | txt | csv | json | terminal
open_browser = true
output_dir = "output"
color = "auto"           # auto | always | never
```

Helpers:

```python
from colorpair import config_paths, write_config_template

config_paths()                    # where colorpair looks for settings
write_config_template("user")     # create a commented settings file ("user" or "project")
```

## Public API

| Name | Description |
| --- | --- |
| `ColorPair` | One pair: `index`, `fill`, `border` (hex strings such as `"#A1B2C3"`). |
| `ColorPairConfig` | Configuration for how pairs are generated and where previews are written. |
| `ColorPairSpace` | The index space. Create one with `ColorPairSpace.from_bits(k)`. |
| `config_paths()` | List the settings files colorpair looks for. |
| `write_config_template(level)` | Create a commented settings file. |

`ColorPairSpace` methods:

- `from_bits(k)`: build a space of `2**k` entries.
- `get_pair(i)`: return the `ColorPair` at index `i`.
- `get_color(i)`: return `(fill, border)` for index `i`.
- `iter_pairs(indices)`: iterate over the pairs for the given indices.
- `show_pairs(indices, ...)`: preview the pairs (see above).

## Quick test

Install from PyPI:

    pip install colorpair

Try it without installing anything: click the badge above to open the notebook in Google Colab, then choose Runtime, Run all.

Example scripts are in the [examples](examples) folder.

## License

colorpair is proprietary, closed-source software. You may install and use it, but you may not modify, redistribute, or reverse engineer it. See the `LICENSE` file for the full terms.

## Authors

Muhammad Zeeshan and Aqsa Kashif
