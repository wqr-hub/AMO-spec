"""Compatibility entry point for the AMO preview validator."""

try:
    from .validator.validate import main
except ImportError:  # Direct execution: python tools/validate.py
    from validator.validate import main


if __name__ == "__main__":
    raise SystemExit(main())
