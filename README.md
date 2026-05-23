# Risk Management and Governance: Construction Job Assignment System

## Project Summary
This repository presents a governance-focused workforce assignment system for a construction company. It combines:
- operational job assignment logic using a **stack**, **queue**, and **recursion**,
- SQLite-based worker and job storage,
- assignment auditability,
- skill-gap detection,
- and a simple predictive backlog analysis to support planning and risk management.

This project is designed to be portfolio-ready and interview-friendly. It demonstrates both:
1. core data structures and recursion, and
2. a more data-science-oriented planning layer built around forecasting assignment pressure.

## Business Framing
In a construction environment, poor assignment logic creates operational risk:
- jobs remain unfilled,
- workers are misallocated,
- deadlines slip,
- and there is weak governance around why certain assignments were made.

This project addresses those risks by:
- loading workers and jobs from a database,
- assigning jobs based on skill compatibility,
- recording assignment outcomes,
- identifying jobs that could not be filled,
- and estimating future backlog growth using a simulation-based forecast.

## Core System Logic
- **Queue**: jobs waiting to be assigned are handled in FIFO order
- **Stack**: workers are considered in LIFO order
- **Recursion**: assignment process repeats until jobs are exhausted or no feasible worker remains

## Governance / Risk Controls
The project includes:
- job assignment tracking,
- unassigned job capture,
- skill mismatch reporting,
- assignment summary metrics,
- and a forecast chart that can be shown as a planning / governance artifact.

## Predictive Component
The predictive graph projects future backlog under uncertain daily demand and assignment capacity.

It estimates:
- incoming jobs,
- jobs completed,
- net backlog over time,
- and uncertainty bands from repeated simulation.

This helps answer:
- Are we likely to accumulate unassigned work?
- When will backlog start to rise?
- Do we need more workers with certain skill categories?

## Files
- `assignment_system.py` — improved job assignment engine with governance metrics
- `assignment_forecast.py` — simulation-based backlog forecast and predictive graph
- `predictive_backlog_forecast.png` — sample planning chart for presentations
- `research_notes.md` — portfolio / interview explanation

## Interview Positioning
This project demonstrates:
- data structure fluency,
- database integration,
- operational risk thinking,
- governance and auditability,
- and basic predictive analytics for workforce planning.
