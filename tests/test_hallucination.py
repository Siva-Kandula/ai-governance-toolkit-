import pytest
from toolkit.hallucination_detector import HallucinationDetector

def test_hallucination_empty_generated():
    detector = HallucinationDetector()
    result = detector.evaluate("Source text", "")
    assert result["hallucination_rate"] == 0.0
    assert result["status"] == "pass"

def test_hallucination_missing_source():
    detector = HallucinationDetector()
    result = detector.evaluate("", "Some generated text")
    assert result["hallucination_rate"] == 1.0
    assert result["status"] == "flagged"

def test_hallucination_exact_match():
    detector = HallucinationDetector()
    text = "The quick brown fox jumps over the lazy dog."
    result = detector.evaluate(text, text)
    # Should have very low hallucination rate (just random jitter in our mock, 
    # but base is 0.0, max is ~0.1)
    assert result["hallucination_rate"] < 0.2
    assert result["status"] == "pass"

def test_hallucination_complete_mismatch():
    detector = HallucinationDetector()
    source = "The quick brown fox jumps over the lazy dog."
    generated = "Apples are delicious and red."
    result = detector.evaluate(source, generated)
    # Overlap is 0, so base hallucination rate is 1.0
    assert result["hallucination_rate"] > 0.8
    assert result["status"] == "flagged_for_review"
