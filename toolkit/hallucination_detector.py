import random

class HallucinationDetector:
    """
    Detects hallucinations by scoring faithfulness of generated text 
    against provided source text. (Mock Implementation)
    """
    
    def evaluate(self, source_text: str, generated_text: str) -> dict:
        """
        Evaluates the generated text for factual inconsistencies.
        In a real scenario, this would use NLI models (e.g., cross-encoders)
        or LLM-as-a-judge approaches to determine entailment.
        """
        if not generated_text:
            return {"hallucination_rate": 0.0, "status": "pass"}
            
        if not source_text:
            return {
                "hallucination_rate": 1.0, 
                "status": "flagged",
                "reason": "No source text provided for grounding."
            }
            
        # Simplified mock logic: if the generated text is much longer or contains
        # completely different words, hallucination rate goes up.
        source_words = set(source_text.lower().split())
        gen_words = set(generated_text.lower().split())
        
        if not source_words:
            return {"hallucination_rate": 1.0, "status": "flagged"}

        # Calculate overlap (Jaccard-like proxy for entailment)
        overlap = len(source_words.intersection(gen_words)) / len(gen_words) if gen_words else 1.0
        
        # Mock hallucination rate (inverse of overlap, with some randomness for demo variance)
        base_rate = max(0.0, 1.0 - overlap)
        jitter = random.uniform(-0.1, 0.1)
        hallucination_rate = min(1.0, max(0.0, base_rate + jitter))

        status = "flagged_for_review" if hallucination_rate > 0.3 else "pass"

        return {
            "hallucination_rate": round(hallucination_rate, 2),
            "status": status,
            "faithfulness_score": round(1.0 - hallucination_rate, 2)
        }
