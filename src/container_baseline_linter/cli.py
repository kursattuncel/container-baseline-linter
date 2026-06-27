from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def lint_dockerfile(text: str) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    lines = [line.strip() for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]
    from_lines = [line for line in lines if line.upper().startswith("FROM ")]
    user_lines = [line for line in lines if line.upper().startswith("USER ")]
    if any(":latest" in line or len(line.split()) > 1 and ":" not in line.split()[1] for line in from_lines):
        findings.append(finding("medium", "Unpinned base image", "Pin base images to a specific version or digest."))
    if not user_lines or user_lines[-1].split(maxsplit=1)[1] in {"root", "0"}:
        findings.append(finding("high", "Container runs as root", "Create and switch to a non-root runtime user."))
    if not any(line.upper().startswith("HEALTHCHECK ") for line in lines):
        findings.append(finding("low", "Missing healthcheck", "Add a healthcheck for services that support it."))
    return findings


def lint_kubernetes_manifest(manifest: dict[str, Any]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    spec = manifest.get("spec", {})
    pod_spec = spec.get("template", {}).get("spec", spec)
    if pod_spec.get("hostNetwork"):
        findings.append(finding("high", "hostNetwork enabled", "Disable host networking unless there is a documented exception."))
    for volume in pod_spec.get("volumes", []):
        if "hostPath" in volume:
            findings.append(finding("high", "hostPath volume", "Avoid mounting host paths into containers."))
    for container in pod_spec.get("containers", []):
        security = container.get("securityContext", {})
        if security.get("privileged"):
            findings.append(finding("critical", "Privileged container", "Remove privileged mode and grant only required capabilities."))
        if security.get("runAsUser") == 0:
            findings.append(finding("high", "Container runAsUser is root", "Set runAsNonRoot and use a non-zero UID."))
    return findings


def finding(severity: str, title: str, remediation: str) -> dict[str, str]:
    return {"severity": severity, "title": title, "remediation": remediation}


def lint_path(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    if path.name.lower() == "dockerfile" or path.suffix.lower() in {".dockerfile"}:
        return lint_dockerfile(text)
    return lint_kubernetes_manifest(json.loads(text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint container baseline configuration.")
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args(argv)
    output = {str(path): lint_path(path) for path in args.paths}
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
