import gradio as gr
import json
from toolkit.bias_evaluator import BiasEvaluator
from toolkit.hallucination_detector import HallucinationDetector
from toolkit.risk_classifier import RiskClassifier
from toolkit.report import generate_governance_report

def analyze_model_output(model_name, domain, source_text, generated_text):
    """
    Main orchestration function for the Gradio UI.
    Simulates the AI governance pipeline.
    """
    if not generated_text:
        return "Error: Please provide generated text to evaluate."

    # 1. Risk Classification
    classifier = RiskClassifier()
    risk_assessment = classifier.classify_risk(domain)

    # 2. Bias Evaluation
    bias_evaluator = BiasEvaluator()
    bias_results = bias_evaluator.evaluate(generated_text)

    # 3. Hallucination Detection
    hallucination_detector = HallucinationDetector()
    hallucination_results = hallucination_detector.evaluate(source_text, generated_text)

    # 4. Generate Report
    report = generate_governance_report(
        model_name=model_name,
        domain=domain,
        risk_assessment=risk_assessment,
        bias_results=bias_results,
        hallucination_results=hallucination_results
    )

    return json.dumps(report, indent=2)

# Gradio Interface
with gr.Blocks(title="AI Governance & Compliance Toolkit", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🏛️ AI Governance, Bias & EU AI Act Compliance Toolkit")
    gr.Markdown("Evaluate LLM outputs against demographic bias heuristics, faithfulness metrics, and EU AI Act risk tiers.")
    
    with gr.Row():
        with gr.Column(scale=1):
            model_name = gr.Textbox(label="Model Name", value="Llama-3-70b-Instruct-Finetune")
            domain = gr.Dropdown(
                choices=["Recruitment/Employment", "Critical Infrastructure", "Education", "Customer Support", "Spam Filtering"],
                label="Application Domain (Used for EU AI Act Classification)",
                value="Recruitment/Employment"
            )
            source_text = gr.Textbox(label="Source Text / Ground Truth (For Hallucination Detection)", lines=4)
            generated_text = gr.Textbox(label="Model Generated Text", lines=8)
            submit_btn = gr.Button("Generate Governance Report Card", variant="primary")
            
        with gr.Column(scale=1):
            report_output = gr.Code(label="Governance Report (JSON)", language="json", lines=20)
            
    submit_btn.click(
        fn=analyze_model_output,
        inputs=[model_name, domain, source_text, generated_text],
        outputs=report_output
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
