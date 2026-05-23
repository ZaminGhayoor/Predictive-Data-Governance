import sqlite3
from collections import Counter
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

RNG_SEED = 42
SIMULATIONS = 500
HORIZON_DAYS = 60

np.random.seed(RNG_SEED)

def load_inputs(db_path="construction_company.db"):
    conn = sqlite3.connect(db_path)
    workers = pd.read_sql_query("SELECT name, skills FROM workers", conn)
    jobs = pd.read_sql_query("SELECT job, type FROM jobs", conn)
    conn.close()
    return workers, jobs

def estimate_capacity(workers):
    # Simple capacity proxy: each worker contributes one daily assignment unit
    return max(len(workers), 1)

def estimate_job_mix(jobs):
    if jobs.empty:
        return {"General": 1.0}
    counts = jobs["type"].value_counts(normalize=True).to_dict()
    return counts

def simulate_backlog(initial_backlog, mean_daily_jobs, daily_capacity, horizon=HORIZON_DAYS, sims=SIMULATIONS):
    paths = np.zeros((sims, horizon))
    for s in range(sims):
        backlog = initial_backlog
        for t in range(horizon):
            incoming = np.random.poisson(mean_daily_jobs)
            completed = min(backlog + incoming, max(0, int(np.random.normal(daily_capacity, 1))))
            backlog = max(0, backlog + incoming - completed)
            paths[s, t] = backlog
    return paths

def main():
    workers, jobs = load_inputs()
    initial_backlog = len(jobs)
    daily_capacity = estimate_capacity(workers) * 0.85
    mean_daily_jobs = max(initial_backlog / 20, 1.0)

    paths = simulate_backlog(initial_backlog, mean_daily_jobs, daily_capacity)

    days = np.arange(1, paths.shape[1] + 1)
    mean_path = paths.mean(axis=0)
    p10 = np.percentile(paths, 10, axis=0)
    p90 = np.percentile(paths, 90, axis=0)

    plt.figure(figsize=(11, 6))
    plt.plot(days, mean_path, linewidth=2, label="Expected backlog")
    plt.fill_between(days, p10, p90, alpha=0.25, label="10th–90th percentile band")
    plt.axhline(initial_backlog, linestyle="--", linewidth=1.5, label="Current backlog")
    plt.title("Projected Job Backlog Under Current Staffing")
    plt.xlabel("Days Ahead")
    plt.ylabel("Open Jobs")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("predictive_backlog_forecast.png", dpi=200)
    plt.show()

    summary = pd.DataFrame({
        "day": days,
        "expected_backlog": mean_path,
        "p10_backlog": p10,
        "p90_backlog": p90
    })
    summary.to_csv("forecast_summary.csv", index=False)
    print("Saved predictive_backlog_forecast.png and forecast_summary.csv")

if __name__ == "__main__":
    main()
