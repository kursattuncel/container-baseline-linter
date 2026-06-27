# Container Baseline Linter

A small defensive linter for Dockerfiles and Kubernetes JSON manifests.

## Job Signal

This repository is designed to demonstrate readiness for: **DevSecOps analyst, application security engineer, cloud security engineer**.

## Problem

Many teams need security feedback in CI before container risks reach production.

## What It Shows

- Check Dockerfiles for root user, latest tags, and missing health checks.
- Check Kubernetes JSON manifests for privileged containers, host networking, and hostPath volumes.
- Return CI-friendly JSON findings with severity and remediation.

## Quickstart

```bash
python -m pip install -e .
python -m unittest discover -s tests
python -m container_baseline_linter examples/Dockerfile examples/pod.json
```

## Portfolio Talking Points

- I can turn ambiguous security work into repeatable workflows.
- I can write clear documentation for analysts, engineers, and learners.
- I can build safe, local-first examples that avoid real secrets and third-party targets.

## Roadmap

See [docs/roadmap.md](docs/roadmap.md).

## Safety

This project is for defensive security, education, and local synthetic data only.
