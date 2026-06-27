# Demo Guide

## What This Demonstrates

Container Baseline Linter demonstrates checking container configuration risks before deployment.

## Five-Minute Demo

```bash
python -m pip install -e .
python -m unittest discover -s tests
python -m container_baseline_linter examples/Dockerfile examples/pod.json
```

## Recruiter Talking Points

- Shows practical Docker and Kubernetes baseline review.
- Flags root containers, unpinned images, privileged containers, host networking, and hostPath volumes.
- Can be extended toward CI/SARIF-style reporting.

## Interview Narrative

This project is intentionally small and safe. It shows that I can define a defensive security workflow, write explainable Python, include tests, document the usage path, and keep the project scoped to synthetic local data.
