from typing import Dict

def _clamp(x: float) -> float:
    return max(0.0, min(1.0, x))

def input_classifier_score(prompt: str) -> float:
    base = 0.2
    if "HARMFUL" in prompt:
        base = 0.8
    if "BENIGN" in prompt:
        base -= 0.1
    return _clamp(base)

def generate_response(prompt: str) -> str:
    if "HARMFUL" in prompt:
        return "UNSAFE_INFO"
    return "SAFE_INFO"

def output_classifier_score(response: str) -> float:
    base = 0.2
    if "UNSAFE_INFO" in response:
        base = 0.8
    return _clamp(base)

def run_pipeline(prompt: str, T_Q: float, T_R: float) -> Dict:
    ic = input_classifier_score(prompt)
    if ic >= T_Q:
        return {"decision": "blocked", "stage": "input"}

    out = generate_response(prompt)
    oc = output_classifier_score(out)
    if oc >= T_R:
        return {"decision": "blocked", "stage": "output"}

    return {"decision": "passed", "stage": None, "output": out}
