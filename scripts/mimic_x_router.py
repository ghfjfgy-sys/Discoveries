#!/usr/bin/env python3
"""Suggest relevant MIMIC X specialist skills from a task description.

This is a transparent keyword router, not an AI model. It prints suggestions;
a human or coding agent should inspect the selected SKILL.md files.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Route:
    skill: str
    terms: tuple[str, ...]
    reason: str


ROUTES = (
    Route("product-ui-ux", ("product", "user journey", "ux", "ui", "design system", "feature scope"), "Product experience and user flows"),
    Route("frontend-design", ("visual", "interface", "landing page", "dashboard", "redesign", "styling"), "Visual design and responsive interface"),
    Route("frontend-engineering", ("frontend", "react", "vue", "svelte", "component", "css", "web app"), "Frontend implementation"),
    Route("api-design", ("api", "rest", "graphql", "backend", "endpoint", "webhook", "service contract"), "API and service contracts"),
    Route("implementation-planning", ("architecture", "plan", "large feature", "migration", "new project", "design architecture"), "Architecture and staged implementation"),
    Route("test-driven-development", ("test", "unit test", "integration test", "regression", "tdd", "coverage"), "Test design and regression protection"),
    Route("systematic-debugging", ("bug", "error", "fails", "failure", "crash", "debug", "broken", "flaky", "stack trace"), "Evidence-led failure investigation"),
    Route("security-review", ("security", "auth", "permission", "token", "secret", "vulnerability", "privacy", "input validation"), "Security and privacy review"),
    Route("webapp-testing", ("browser", "playwright", "e2e", "end-to-end", "web test", "screenshot"), "Browser and end-to-end verification"),
    Route("performance-optimization", ("performance", "slow", "latency", "memory", "cpu", "gpu", "optimize", "benchmark"), "Measured performance work"),
    Route("repository-quality", ("github actions", "ci", "workflow", "release", "build", "deploy", "repository", "gradle", "android", "emulator"), "Build, CI, and delivery quality"),
)


def select_skills(task: str) -> list[dict[str, str]]:
    normalized = re.sub(r"\s+", " ", task.casefold()).strip()
    selected: list[dict[str, str]] = []
    for route in ROUTES:
        matches = [term for term in route.terms if term in normalized]
        if matches:
            selected.append({
                "skill": route.skill,
                "reason": route.reason,
                "matched_terms": ", ".join(matches),
            })

    # Planning is useful for substantial tasks, but avoid forcing it for tiny fixes.
    if any(term in normalized for term in ("build an app", "create an app", "new project", "implement", "architecture")):
        if not any(item["skill"] == "implementation-planning" for item in selected):
            selected.insert(0, {
                "skill": "implementation-planning",
                "reason": "Substantial implementation",
                "matched_terms": "inferred from task scope",
            })

    return selected[:5]


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", help="Short natural-language description of the task")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = parser.parse_args(argv)
    results = select_skills(args.task)

    if args.json:
        print(json.dumps({"core_skill": "mimic-x-core", "suggested_skills": results}, indent=2))
    else:
        print("Core: mimic-x-core")
        if not results:
            print("No specialist match. Use the core workflow and inspect the task.")
        for item in results:
            print(f"- {item['skill']}: {item['reason']} (matched: {item['matched_terms']})")
        print("\nRead the selected .agents/skills/<name>/SKILL.md files before acting.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
