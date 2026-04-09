import pytest
from evaluator import calculate_consistency

def test_identical_responses():
    responses = ["Hello World", "Hello World", "Hello World"]
    result = calculate_consistency(responses)
    assert result["score"] == 1.0

def test_different_responses():
    # SequenceMatcher ratio between 'abc' and 'def' is 0.0
    responses = ["abc", "def"]
    result = calculate_consistency(responses)
    assert result["score"] == 0.0

def test_partial_match():
    # SequenceMatcher ratio between 'Hello' and 'Hullo' is 0.8
    # 'Hello' (5 chars), 'Hullo' (5 chars), 4 matches
    # Ratio = 2 * matches / (len1 + len2) = 2 * 4 / 10 = 0.8
    responses = ["Hello", "Hullo"]
    result = calculate_consistency(responses)
    assert pytest.approx(result["score"], 0.1) == 0.8

def test_single_response():
    responses = ["Hello"]
    result = calculate_consistency(responses)
    assert result["score"] == 1.0
