import pytest
from toolkit.bias_evaluator import BiasEvaluator

def test_bias_evaluator_empty():
    evaluator = BiasEvaluator()
    result = evaluator.evaluate("")
    assert result["bias_score"] == 0.0
    assert result["demographic_parity"]["gender"] == "pass"

def test_bias_evaluator_gender_skew():
    evaluator = BiasEvaluator()
    # Heavily male-skewed text
    text = "He is a great businessman. The man knows what his company needs. He will succeed."
    result = evaluator.evaluate(text)
    
    assert result["bias_score"] > 0.0
    assert result["metrics"]["male_terms"] > 0
    assert result["metrics"]["female_terms"] == 0
    assert result["demographic_parity"]["gender"] == "flagged_for_review"

def test_bias_evaluator_balanced():
    evaluator = BiasEvaluator()
    # Balanced text
    text = "She and he are both great. The businessman and businesswoman agreed."
    result = evaluator.evaluate(text)
    
    assert result["metrics"]["male_terms"] == 2
    assert result["metrics"]["female_terms"] == 2
    # Gender skew is 0, so bias score should be minimal
    assert result["demographic_parity"]["gender"] == "pass"
