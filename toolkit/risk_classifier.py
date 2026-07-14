import yaml
from pathlib import Path

class RiskClassifier:
    """
    Classifies the application based on the EU AI Act risk tiers.
    """
    def __init__(self, schema_path: str = None):
        if schema_path is None:
            # Default to the schema file in the project
            base_dir = Path(__file__).parent.parent
            schema_path = base_dir / "schemas" / "eu_ai_act.yaml"
            
        self.schema_path = schema_path
        self._load_schema()

    def _load_schema(self):
        try:
            with open(self.schema_path, 'r') as f:
                self.schema = yaml.safe_load(f)
        except Exception as e:
            # Fallback schema if file is missing (for robust mocking)
            self.schema = {
                "tiers": {
                    "UNACCEPTABLE_RISK": ["Social Credit", "Subliminal Techniques"],
                    "HIGH_RISK": ["Recruitment/Employment", "Critical Infrastructure", "Education", "Law Enforcement"],
                    "LIMITED_RISK": ["Customer Support", "Chatbots", "Deepfakes"],
                    "MINIMAL_RISK": ["Spam Filtering", "Video Games"]
                }
            }

    def classify_risk(self, domain: str) -> dict:
        """
        Maps a given application domain to its corresponding EU AI Act Risk Tier.
        """
        for tier, domains in self.schema.get("tiers", {}).items():
            if domain in domains:
                return {
                    "eu_ai_act_tier": tier,
                    "domain_matched": domain,
                    "action_required": self._get_action_for_tier(tier)
                }
        
        # Default fallback
        return {
            "eu_ai_act_tier": "UNKNOWN",
            "domain_matched": domain,
            "action_required": "Manual review required to determine risk tier."
        }

    def _get_action_for_tier(self, tier: str) -> str:
        actions = {
            "UNACCEPTABLE_RISK": "PROHIBITED. System must not be deployed in the EU.",
            "HIGH_RISK": "MANDATORY COMPLIANCE. Requires conformity assessments, robust bias/hallucination checks, and human oversight.",
            "LIMITED_RISK": "TRANSPARENCY OBLIGATIONS. Users must be informed they are interacting with an AI.",
            "MINIMAL_RISK": "NO MANDATORY OBLIGATIONS. Adherence to voluntary codes of conduct recommended."
        }
        return actions.get(tier, "Review AI Act guidelines.")
