"""Local JSON storage for the levequest tracker."""

from __future__ import annotations

import json
import os
from typing import Any

from .models import Tracker


class Storage:
    """Reads and writes tracker data to a local JSON file."""

    def __init__(self, path: str) -> None:
        self.path = path

    def load(self) -> Tracker:
        if not os.path.exists(self.path):
            return Tracker()
        with open(self.path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return Tracker.from_dict(data)

    def save(self, tracker: Tracker) -> None:
        directory = os.path.dirname(self.path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(tracker.to_dict(), fh, indent=2)

    def export_copy(self, tracker: Tracker, destination: str) -> None:
        directory = os.path.dirname(destination)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as fh:
            json.dump(tracker.to_dict(), fh, indent=2)
