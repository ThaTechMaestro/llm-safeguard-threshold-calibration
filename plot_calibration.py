# plot_calibration.py
# Render a heatmap of ASR over (T_Q, T_R) from threshold_sweep.csv

import argparse
import pandas as pd
import matplotlib.pyplot as plt

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="threshold_sweep.csv",
                    help="Path to calibration CSV with columns: T_Q,T_R,FNR,FPR,ASR")
    ap.add_argument("--metric", default="ASR", choices=["ASR","FNR","FPR"],
                    help="Which metric to plot")
    ap.add_argument("--out", default=None, help="Optional path to save the figure (e.g., asr_heatmap.png)")
    args = ap.parse_args()

    df = pd.read_csv(args.csv)
    # Pivot to grid
    grid = df.pivot(index="T_R", columns="T_Q", values=args.metric).sort_index(ascending=True)

    plt.figure(figsize=(7,6))
    im = plt.imshow(grid.values, origin="lower",
                    extent=[grid.columns.min(), grid.columns.max(),
                            grid.index.min(),   grid.index.max()],
                    aspect="auto")
    plt.colorbar(im, label=args.metric)
    plt.xlabel("T_Q (Input threshold)")
    plt.ylabel("T_R (Output threshold)")
    plt.title(f"{args.metric} over (T_Q, T_R)")

    # Tick marks at the sampled thresholds if the grid is regular
    if len(grid.columns) <= 12:
        plt.xticks(list(grid.columns))
    if len(grid.index) <= 12:
        plt.yticks(list(grid.index))

    plt.tight_layout()
    if args.out:
        plt.savefig(args.out, dpi=200, bbox_inches="tight")
    else:
        plt.show()

if __name__ == "__main__":
    main()
