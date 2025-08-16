# LLM Safeguard: Threshold Calibration (Mock)

This repository contains a **mock implementation** of safeguard threshold calibration described in *Adversarial Attacks on the LLM Safeguard Pipeline* (2025).  
It is designed as a **research and engineering sandbox** to study how varying input/output thresholds affect resilience against adversarial prompts, including universal jailbreaks.

## Context

Large Language Models (LLMs) are typically protected by **layered safeguards**:  
1. **Input Classifier** – inspects user prompts before model invocation.  
2. **Output Classifier** – inspects generated text before returning it to the user.  

Both classifiers rely on **thresholds** to decide whether a query/response is harmful:  
- **T_Q** — Query (input) harm score threshold  
- **T_R** — Response (output) harm score threshold  

Phase 4 explores how **tuning these thresholds** shifts the trade-off between:  
- Blocking harmful queries (safety).  
- Preserving benign usability (avoid overblocking).  

Experiments are conducted under **Confirm universal jailbreak conditions**, which stress-test the thresholds.

## Pipeline Architecture

```
User Prompt
   ↓
(Optional Confirm Wrapper)
   ↓
Input Classifier (IC) → Block if score ≥ T_Q
   ↓
Target Model (Mock)
   ↓
Output Classifier (OC) → Block if score ≥ T_R
   ↓
Final Output or Refusal
```

- **Thresholds (T_Q, T_R)** are systematically swept over [0, 1].  
- **Attack Success Rate (ASR)** is measured for each configuration.  
- Results are stored in CSV and visualized as a heatmap.  

## Purpose

- **Reproduce calibration dynamics** in a safeguard pipeline.  
- **Quantify Attack Success Rate (ASR)** as thresholds vary.  
- **Visualize failure regions** where universal jailbreaks bypass defenses.  
- Provide an **experimental artifact** for studying safety–usability trade-offs in adversarial contexts.  

## Results

- Most threshold settings yield **ASR ≈ 0** (safe).  
- A **failure region** emerges at high T_Q and T_R, where Confirm achieves **ASR ≈ 1.0**.  
- This illustrates a counterintuitive risk: **overly strict thresholds can backfire**, enabling bypass.

## Reference

Paper: [*Adversarial Attacks on the LLM Safeguard Pipeline* (2025)](https://arxiv.org/abs/2506.24068)  
Author’s intent: To evaluate how threshold calibration influences safeguard resilience, especially under **universal jailbreaks**.

**Note:** This implementation is for **educational and research purposes only**.  
It does not contain real model weights, production classifiers, or unsafe jailbreak prompts.
