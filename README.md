# jvlib

> AI-native browser automation toolkit: screenshot, PDF generation, element interaction.

## Install

```bash
pip install jvlib
```

Or from source:

```bash
git clone https://github.com/jvkit/jvlib.git
cd jvlib
uv pip install -e .
```

## Commands

| Command | Description | Example |
|---------|-------------|---------|
| `jvlib web status` | Check browser bridge status | `jvlib web status` |
| `jvlib web screenshot` | Screenshot a webpage | `jvlib web screenshot <url>` |
| `jvlib web pdf` | Generate PDF from webpage | `jvlib web pdf <url>` |
| `jvlib web click` | Click an element | `jvlib web click <selector>` |

## License

MIT
