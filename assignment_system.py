from collections import deque, Counter
import sqlite3

# ---------------------------------------
# Database load
# ---------------------------------------
conn = sqlite3.connect("construction_company.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS workers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    skills TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job TEXT,
    type TEXT
)
""")

conn.commit()

cursor.execute("SELECT name, skills FROM workers")
workers_data = cursor.fetchall()
workers = [{"name": name, "skills": [s.strip() for s in skills.split(",") if s.strip()]} for name, skills in workers_data]

cursor.execute("SELECT job, type FROM jobs")
jobs_data = cursor.fetchall()
job_queue = deque([{"job": job, "type": job_type} for job, job_type in jobs_data])

# LIFO stack of workers
worker_stack = list(workers)

assignments = []
unassigned_jobs = []
attempt_log = []

# ---------------------------------------
# Recursive assignment
# ---------------------------------------
def assign_jobs():
    if not job_queue:
        return

    if not worker_stack:
        print("No more available workers to assign jobs.")
        while job_queue:
            leftover = job_queue.popleft()
            unassigned_jobs.append(leftover)
        return

    job = job_queue.popleft()
    worker = worker_stack.pop()

    has_skill = job["type"] in worker["skills"]

    attempt_log.append({
        "worker": worker["name"],
        "job": job["job"],
        "job_type": job["type"],
        "has_skill": has_skill
    })

    if has_skill:
        print(f"Assigning job '{job['job']}' ({job['type']}) to {worker['name']}")
        assignments.append((worker["name"], job["job"], job["type"]))
    else:
        print(f"{worker['name']} lacks skill for '{job['job']}' ({job['type']}) — re-queuing job and putting worker back")
        job_queue.append(job)
        worker_stack.insert(0, worker)

        # Governance safeguard:
        # if everyone in the current stack lacks the job skill, mark as unassigned
        if all(job["type"] not in w["skills"] for w in worker_stack):
            stuck_job = job_queue.pop()
            print(f"No worker currently has skill for '{stuck_job['job']}' ({stuck_job['type']})")
            unassigned_jobs.append(stuck_job)

    assign_jobs()

# ---------------------------------------
# Run
# ---------------------------------------
print("Starting job assignments...\n")
assign_jobs()

print("\nFinal Assignments:")
for name, job, job_type in assignments:
    print(f"- {name} -> {job} ({job_type})")

# ---------------------------------------
# Governance summary
# ---------------------------------------
assigned_count = len(assignments)
unassigned_count = len(unassigned_jobs)

job_type_counts = Counter([j["type"] for j in unassigned_jobs])
worker_skill_counts = Counter(skill for w in workers for skill in w["skills"])

print("\n=== GOVERNANCE SUMMARY ===")
print("Workers loaded:", len(workers))
print("Jobs loaded:", len(jobs_data))
print("Assigned jobs:", assigned_count)
print("Unassigned jobs:", unassigned_count)

if unassigned_jobs:
    print("\nUnassigned job types:")
    for k, v in job_type_counts.items():
        print(f"- {k}: {v}")

print("\nWorker skill coverage:")
for k, v in worker_skill_counts.items():
    print(f"- {k}: {v}")

conn.close()
