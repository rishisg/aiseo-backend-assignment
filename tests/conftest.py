"""
Pytest configuration.

Purpose:
- Ensure project root is on Python path for imports like `import app...`
- Keeps tests stable across environments and CI systems.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
