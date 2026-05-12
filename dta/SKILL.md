---
name: dta
description: >-
  Read and analyze Stata (.dta) files with pandas. Invoked when user asks to
  read/open/view/load a .dta file, Stata dataset, or do-file data. Trigger
  phrases: .dta, dta 文件, Stata data, read_dta, stata file, 读取dta,
  stata数据, do file data, pyreadstat.
dependencies: python>=3.8, pandas>=1.5.0, pyreadstat>=1.2.0
---

# Stata (.dta) File Reading & Analysis

## Overview

Read `.dta` files using **pandas** with the **pyreadstat** backend, which
supports Stata formats 1–119 (including Stata 14+ 117/118/119 formats).
The older `pandas.io.stata.StataReader` backend does NOT support Stata 14+
files, so always use pyreadstat.

## Quick Start

```python
import pandas as pd

df = pd.read_stata("data.dta")
print(df.shape)
print(df.head())
print(df.info())
```

## Reading .dta Files

### Basic Read
```python
import pandas as pd
df = pd.read_stata("file.dta")
```

### Read with Metadata (variable labels, value labels)
```python
import pyreadstat

df, meta = pyreadstat.read_dta("file.dta")
print(meta.column_names)          # All column names
print(meta.column_labels)         # Variable labels from Stata
print(meta.value_labels)          # Dict of {col: {code: label}}
print(meta.file_label)            # Dataset label
print(meta.notes)                 # Dataset notes
```

### Metadata Only (skip data, fast peek)
```python
_, meta = pyreadstat.read_dta("large_file.dta", metadataonly=True)
print(f"Rows: {meta.number_rows}, Cols: {meta.number_columns}")
print(meta.column_names)
```

## Standard Workflow

When a user asks to look at a .dta file, follow this workflow:

### Step 1 — Check dependencies
```python
try:
    import pyreadstat
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyreadstat"])
```

### Step 2 — Peek metadata first
For files > 50MB, always read `metadataonly=True` first so you know the
structure before loading data.

### Step 3 — Load with pyreadstat for full metadata
```python
import pyreadstat
df, meta = pyreadstat.read_dta("file.dta")
```

### Step 4 — Show overview
- `df.shape` — rows and columns
- `df.dtypes` — column types
- `df.head(8)` and `df.tail(3)` — first and last rows
- `meta.column_labels` — variable descriptions (if any)
- `meta.value_labels` — labeled value mappings (if any)

### Step 5 — Show value labels clearly
When the dataset has labeled values (common in survey data), print the mapping:
```python
for col, labels in meta.value_labels.items():
    print(f"\n{col}:")
    for code, label in labels.items():
        print(f"  {code} = {label}")
```

## Handling Large Files

- **>50MB / >500k rows**: Use `metadataonly=True` first, then `pyreadstat.read_dta()` limited by `nrows=1000` for preview.
- **Full read needed**: Use `pyreadstat.read_dta_in_chunks()` for iterative chunk processing.
  ```python
  import pyreadstat
  for df_chunk, meta in pyreadstat.read_file_in_chunks("large.dta", chunksize=50000):
      # process chunk
      print(df_chunk.shape)
  ```

## Value Labels vs. Categories

By default `pd.read_stata(convert_categoricals=True)` converts labeled columns
to pandas Categorical types. The displayed value is the *label*, not the code.

- `True` (default): Column shows label strings (e.g. "male", "female")
- `False`: Column shows numeric codes (e.g. 1, 2)

Prefer `True` for readability. When user needs the codes, use `pyreadstat.read_dta()`
and check `meta.value_labels`.

## Converting to Other Formats

```python
# To CSV
df.to_csv("output.csv", index=False)

# To Excel
df.to_excel("output.xlsx", index=False, engine="openpyxl")

# To Parquet
df.to_parquet("output.parquet", index=False)
```

## Encoding Notes

Stata files use the encoding they were created with. If Chinese characters
display as garbled text, try:
```python
df, meta = pyreadstat.read_dta("file.dta", encoding="gbk")
# or
df, meta = pyreadstat.read_dta("file.dta", encoding="utf-8")
```

## Code Style
- Write minimal Python, no unnecessary comments or print statements.
- Use `pyreadstat.read_dta()` as the primary API (it gives metadata + data in one call).
- When the user only needs a quick look, don't over-engineer — just load and `head()`.
