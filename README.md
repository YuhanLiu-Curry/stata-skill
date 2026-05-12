# Stata (.dta) Skill for Claude Code

A Claude Code skill that enables Claude to read, preview, and analyze Stata
`.dta` files using pandas + pyreadstat.

## Requirements

- Python 3.8+
- [pandas](https://pandas.pydata.org/) >= 1.5.0
- [pyreadstat](https://github.com/Roche/pyreadstat) >= 1.2.0

## Installation

### 1. Install the skill

```bash
# User-level (available in all projects)
git clone https://github.com/YOUR_USERNAME/stata-skill.git
cp -r stata-skill/dta ~/.claude/skills/dta

# Or project-level (for a single repo)
cp -r stata-skill/dta /path/to/your-project/.claude/skills/dta
```

### 2. Install Python dependencies

```bash
pip install pandas pyreadstat
```

## Usage

Once installed, Claude Code will auto-discover the skill. Trigger it by
mentioning .dta files in conversation, or invoke it manually:

```
/dta
```

### Example prompts

- "帮我看看这个 survey.dta 文件里有什么数据"
- "Load the .dta file and show me the first 10 rows"
- "Read D:\data\panel.dta and check value labels"

## What it does

- Reads `.dta` files (Stata formats 1–119, including 117/118/119)
- Displays data overview: shape, column names, types, first/last rows
- Shows Stata value labels and variable labels
- Handles large files gracefully (metadata peek, chunked reading)
- Converts to CSV, Excel, or Parquet on request
- Handles non-ASCII encodings (GBK, UTF-8) for Chinese text

## License

MIT
