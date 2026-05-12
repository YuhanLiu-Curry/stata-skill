"""Check environment for the stata-skill dependencies."""
import sys

def main():
    errors = []
    warnings = []

    py_ver = sys.version_info
    if py_ver < (3, 8):
        errors.append(f"Python >= 3.8 required, found {py_ver.major}.{py_ver.minor}")

    try:
        import pandas as pd
        pd_ver = tuple(int(x) for x in pd.__version__.split(".")[:2])
        if pd_ver < (1, 5):
            warnings.append(f"pandas >= 1.5.0 recommended, found {pd.__version__}")
    except ImportError:
        errors.append("pandas not installed. Run: pip install pandas>=1.5.0")

    try:
        import pyreadstat as prs
    except ImportError:
        errors.append("pyreadstat not installed. Run: pip install pyreadstat>=1.2.0")

    if errors:
        print("ERRORS:")
        for e in errors:
            print(f"  - {e}")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  - {w}")
    if not errors and not warnings:
        print("OK: All dependencies satisfied.")
        print(f"  Python {py_ver.major}.{py_ver.minor}.{py_ver.micro}")
        import pandas
        print(f"  pandas {pandas.__version__}")
        import pyreadstat
        print(f"  pyreadstat {pyreadstat.__version__}")

    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
