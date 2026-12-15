"""Unit-Tests für die TODO-Geschäftslogik."""

import pytest
import sys
import tempfile
from pathlib import Path

# Pfad zum src-Verzeichnis hinzufügen, damit imports funktionieren
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hello import hello_world


class TestTodoManager:

    def teardown_method(self) -> None:
        """Säubert nach jedem Test."""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

