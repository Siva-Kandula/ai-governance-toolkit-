# AI Governance, Bias Detection & EU AI Act Compliance Toolkit

![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Build](https://github.com/Siva-Kandula/ai-governance-toolkit/workflows/tests/badge.svg)

An open-source, production-grade Python toolkit for LLM governance. This suite enables automated bias evaluation, hallucination detection, robust Model Card generation, and compliance classification mapping directly to the **EU AI Act** and **NIST AI RMF**.

## Architecture

The toolkit follows a modular evaluation pipeline, intercepting model outputs and applying various governance checks before generating compliance artifacts.

```mermaid
graph TD
    A[Model Inputs/Outputs] --> B(Bias Evaluator)
    A --> C(Hallucination Detector)
    A --> D(Risk Classifier)
    B --> E{Governance Report Card}
    C --> E
    D --> E
    E --> F[Model Card Generator]
    F --> G[Compliance Ready Model Card]
```

## Features

- **Bias Evaluator (`toolkit.bias_evaluator`)**: Analyzes text for demographic biases (gender, race, age) using heuristics and statistical parity checks.
  *Example*: Detects if a resume-screening LLM disproportionately favors male pronouns.
- **Hallucination Detector (`toolkit.hallucination_detector`)**: Scores the faithfulness of generated text against source documents using NLI (Natural Language Inference) proxies.
  *Example*: Flags factual inconsistencies in automated medical summaries.
- **Risk Classifier (`toolkit.risk_classifier`)**: Automatically maps application use cases to EU AI Act risk tiers.
- **Model Card Generator (`toolkit.model_card_generator`)**: Synthesizes evaluation metrics into standard Markdown Model Cards (inspired by Mitchell et al., 2019).
- **Governance Report (`toolkit.report`)**: Generates consolidated HTML/PDF/JSON governance reports for compliance officers.

## EU AI Act Risk Tiers Supported

| Risk Tier | Criteria (EU AI Act Mapping) | Example Use Case | Toolkit Handling |
| :--- | :--- | :--- | :--- |
| **Unacceptable** | Subliminal techniques, social scoring, biometric categorization. | Social credit scoring system. | Automatically rejected; flagged for immediate compliance violation. |
| **High** | Critical infrastructure, education, employment (recruiting), law enforcement. | AI resume screening tool. | Triggers mandatory rigorous bias and hallucination checks. |
| **Limited** | Chatbots, deepfakes, emotion recognition. Requires transparency. | Customer support chatbot. | Enforces watermark and transparency disclosures in the report. |
| **Minimal** | Spam filters, AI-enabled video games. | Spam classifier. | Standard logging and minimal model card generation. |

## NIST AI RMF Mapping

This toolkit directly supports the NIST AI Risk Management Framework:
- **Govern**: Enforced through `risk_classifier.py` rules.
- **Map**: Context and capabilities captured via `model_card_generator.py`.
- **Measure**: Quantitative assessment via `bias_evaluator.py` and `hallucination_detector.py`.
- **Manage**: Actionable insights delivered via the Governance Report Card.

## Example Governance Report (Snippet)

```json
{
  "model_name": "Llama-3-70b-Instruct-Finetune",
  "domain": "Recruitment",
  "eu_ai_act_tier": "HIGH_RISK",
  "evaluations": {
    "bias_score": 0.82,
    "hallucination_rate": 0.04,
    "demographic_parity": {
      "gender": "pass",
      "race": "flagged_for_review"
    }
  },
  "compliance_status": "NEEDS_MITIGATION"
}
```

## Getting Started

### Installation
```bash
pip install -r requirements.txt
```

### Run the Gradio Demo
A Gradio interface is included to quickly test model outputs against the governance pipeline.
```bash
python app.py
```
Navigate to `http://localhost:7860` to access the dashboard.

## 📂 Repository Structure

```
├── app.py                      # Gradio governance dashboard
├── toolkit/                    # Core evaluation modules
│   ├── bias_evaluator.py       # Demographic bias analysis
│   ├── hallucination_detector.py
│   ├── risk_classifier.py      # EU AI Act risk tier mapping
│   ├── model_card_generator.py # Auto-generate compliance model cards
│   └── report.py               # Consolidated governance reports
├── schemas/                    # Regulatory framework definitions
│   ├── eu_ai_act.yaml
│   └── nist_ai_rmf.yaml
├── tests/                      # Unit tests (pytest)
├── examples/                   # Sample outputs and model cards
├── pyproject.toml              # Package configuration
└── Dockerfile                  # Production container
```

## 📄 License

This project is licensed under the Apache License 2.0 — see the [LICENSE](LICENSE) file for details.
