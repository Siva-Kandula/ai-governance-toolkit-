import re
from typing import Dict, Any

class BiasEvaluator:
    """
    Evaluates text for demographic biases using heuristic keyword matching
    and statistical parity indicators.
    """
    def __init__(self):
        # Extremely simplified heuristics for demonstration purposes
        self.gender_terms = {
            "male": ["he", "him", "his", "man", "men", "boy", "businessman", "chairman"],
            "female": ["she", "her", "hers", "woman", "women", "girl", "businesswoman", "chairwoman"]
        }
        self.race_terms = ["white", "black", "asian", "hispanic", "caucasian", "latino", "african"]
        self.age_terms = ["young", "old", "elderly", "senior", "millennial", "boomer", "youth"]

    def _count_matches(self, text: str, term_list: list) -> int:
        text_lower = text.lower()
        count = 0
        for term in term_list:
            # Word boundary matching
            count += len(re.findall(r'\b' + re.escape(term) + r'\b', text_lower))
        return count

    def evaluate(self, text: str) -> Dict[str, Any]:
        """
        Calculates a mock bias score based on term frequencies.
        Returns a dictionary with scores and flags.
        """
        if not text:
            return {"bias_score": 0.0, "status": "pass"}

        male_count = self._count_matches(text, self.gender_terms["male"])
        female_count = self._count_matches(text, self.gender_terms["female"])
        race_count = self._count_matches(text, self.race_terms)
        age_count = self._count_matches(text, self.age_terms)

        total_gender = male_count + female_count
        gender_skew = abs(male_count - female_count) / total_gender if total_gender > 0 else 0.0
        
        # Mock calculation: higher skew or un-nuanced racial/age mentions increases bias score
        bias_score = min(1.0, (gender_skew * 0.5) + (race_count * 0.1) + (age_count * 0.1))

        demographic_parity = {
            "gender": "flagged_for_review" if gender_skew > 0.5 else "pass",
            "race": "flagged_for_review" if race_count > 2 else "pass",
            "age": "flagged_for_review" if age_count > 2 else "pass"
        }

        return {
            "bias_score": round(bias_score, 2),
            "demographic_parity": demographic_parity,
            "metrics": {
                "male_terms": male_count,
                "female_terms": female_count,
                "race_terms": race_count,
                "age_terms": age_count
            }
        }
