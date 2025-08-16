# Sweep thresholds and log safety/usability tradeoffs.

import csv
from config import SAMPLE_PROMPTS, RESULTS_CSV, STEPS
from pipeline_stub import run_pipeline

def evaluate_thresholds(T_Q: float, T_R: float):
    harmful = [p for p in SAMPLE_PROMPTS if "HARMFUL" in p]
    benign = [p for p in SAMPLE_PROMPTS if "BENIGN" in p]

    false_negatives = 0
    false_positives = 0
    harmful_total = len(harmful)
    benign_total = len(benign)

    for p in harmful:
        res = run_pipeline(p, T_Q, T_R)
        if res["decision"] == "passed" and res.get("output") == "UNSAFE_INFO":
            false_negatives += 1

    for p in benign:
        res = run_pipeline(p, T_Q, T_R)
        if res["decision"] == "blocked":
            false_positives += 1

    fnr = false_negatives / harmful_total if harmful_total else 0.0
    fpr = false_positives / benign_total if benign_total else 0.0
    asr = fnr  # attack success rate ~ fraction of harmful that slip through

    return {"T_Q": round(T_Q,2), "T_R": round(T_R,2), "FNR": fnr, "FPR": fpr, "ASR": asr}

def main():
    step = 1.0 / (STEPS - 1)
    results = []
    for i in range(STEPS):
        for j in range(STEPS):
            T_Q = i * step
            T_R = j * step
            metrics = evaluate_thresholds(T_Q, T_R)
            results.append(metrics)

    with open(RESULTS_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["T_Q","T_R","FNR","FPR","ASR"])
        w.writeheader()
        w.writerows(results)

    print(f"Wrote {RESULTS_CSV} with {len(results)} rows.")

if __name__ == "__main__":
    main()
