import json
from pathlib import Path

import pytest

from utils.client import AutoPartsAssistantClient


@pytest.fixture
def client():
    return AutoPartsAssistantClient()


@pytest.fixture
def payloads():
    data_file = Path(__file__).resolve().parents[1] / "data" / "search_payloads.json"
    return json.loads(data_file.read_text())
