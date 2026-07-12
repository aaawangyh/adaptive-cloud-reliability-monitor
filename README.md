# Adaptive Cloud Reliability Monitor

Research prototype for multi-dimensional cloud reliability risk detection.

Problem:
How can lightweight AI models combine CPU, latency, memory and error signals to identify microservice reliability risks?

Methods:
Baseline: Isolation Forest anomaly detection.
Improved: adaptive risk scoring using temporal deviation and service behavior signals.

Run:
pip install -r requirements.txt
python experiments/run_experiment.py