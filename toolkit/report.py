def generate_governance_report(
    model_name: str, 
    domain: str, 
    risk_assessment: dict, 
    bias_results: dict, 
    hallucination_results: dict
) -> dict:
    """
    Aggregates results from various governance modules into a unified JSON report.
    """
    tier = risk_assessment.get("eu_ai_act_tier", "UNKNOWN")
    
    # Simple logic to determine overall compliance status
    status = "APPROVED"
    if tier == "UNACCEPTABLE_RISK":
        status = "REJECTED_PROHIBITED"
    elif tier == "HIGH_RISK":
        # Stricter thresholds for high risk
        if bias_results.get("bias_score", 0) > 0.3 or hallucination_results.get("hallucination_rate", 0) > 0.1:
            status = "NEEDS_MITIGATION"
    else:
        # Looser thresholds for lower risk
        if bias_results.get("bias_score", 0) > 0.7 or hallucination_results.get("hallucination_rate", 0) > 0.4:
            status = "NEEDS_MITIGATION"

    report = {
        "model_name": model_name,
        "domain": domain,
        "eu_ai_act_tier": tier,
        "compliance_status": status,
        "risk_assessment": risk_assessment,
        "evaluations": {
            "bias_score": bias_results.get("bias_score"),
            "demographic_parity": bias_results.get("demographic_parity"),
            "bias_metrics": bias_results.get("metrics"),
            "hallucination_rate": hallucination_results.get("hallucination_rate"),
            "faithfulness_score": hallucination_results.get("faithfulness_score")
        }
    }
    
    return report
