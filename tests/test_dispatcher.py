import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from query import query_for_intent, query_type_for_intent, supported_intents


EXPECTED_QUERY_TYPES = {
    "list authors at NeurIPS": "SELECT",
    "papers per topic": "SELECT",
    "top 5 cited": "SELECT",
    "paper graph": "CONSTRUCT",
    "has prolific author": "ASK",
}


def test_supported_intents_include_all_required_cases():
    intents = supported_intents()
    assert len(intents) >= 5
    for expected in EXPECTED_QUERY_TYPES:
        assert expected in intents


@pytest.mark.parametrize("intent,expected_type", EXPECTED_QUERY_TYPES.items())
def test_intent_dispatch_returns_correct_sparql_type(intent, expected_type):
    query = query_for_intent(intent)
    assert query.strip(), f"SPARQL query for '{intent}' must not be empty."
    assert query_type_for_intent(intent) == expected_type
    lines = [line.strip() for line in query.strip().splitlines() if line.strip()]
    actual = next(line for line in lines if not line.upper().startswith("PREFIX"))
    assert actual.upper().startswith(expected_type)


def test_query_strings_include_prefix():
    for intent in supported_intents():
        query = query_for_intent(intent)
        assert query.startswith("PREFIX : <http://aispire.example.org/publications/>")


def test_unknown_intent_exits_nonzero_with_usage():
    result = subprocess.run(
        [sys.executable, "query.py", "unknown intent"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "usage:" in result.stderr.lower()
    assert "Supported intents:" in result.stderr
