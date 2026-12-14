#!/usr/bin/env python3
"""Sync upstream OSS PR table in README.md and render dark/light OSS Impact SVGs.

Uses only the Python standard library and GitHub GraphQL API.
"""

from __future__ import annotations

import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "zhichenghe")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
REPO_ROOT = Path(__file__).resolve().parents[2]
README_PATH = REPO_ROOT / "README.md"
ASSETS_DIR = REPO_ROOT / "assets"

QUERY = """
query($login: String!) {
  user(login: $login) {
    pullRequests(first: 100, orderBy: {field: CREATED_AT, direction: DESC}) {
      nodes {
        number
        title
        url
        state
        merged
        createdAt
        repository {
          nameWithOwner
          isPrivate
          stargazerCount
          primaryLanguage {
            name
          }
        }
      }
    }
    repository(name: "mcp-guard-go") {
      stargazerCount
      latestRelease {
        tagName
      }
    }
  }
}
"""

REPO_CATEGORY = {
    "helm/helm": "CNCF · K8s",
    "cloudwego/eino": "Go LLM/Agent",
    "google/adk-go": "Google Agent Kit",
    "cloudwego/eino-ext": "Eino Extensions",
    "mark3labs/mcp-go": "Go MCP SDK",
}

REPO_SHORT_NAME = {
    "helm/helm": "Helm",
    "cloudwego/eino": "Eino",
    "google/adk-go": "ADK-Go",
    "cloudwego/eino-ext": "Eino-Ext",
    "mark3labs/mcp-go": "mcp-go",
}


def resolve_token() -> str:
    if TOKEN:
        return TOKEN
    try:
        res = subprocess.run(
            ["gh", "auth", "token"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return res.stdout.strip()
    except Exception:
        return ""


def fetch_oss_data() -> tuple[list[dict], dict]:
    token = resolve_token()
    if not token:
        raise RuntimeError("GITHUB_TOKEN environment variable (or gh CLI auth) is required")

    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-profile-sync",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")

    user_data = data["data"]["user"]
    nodes = user_data["pullRequests"]["nodes"]
    upstream: list[dict] = []
    for pr in nodes:
        repo = pr["repository"]
        if repo["isPrivate"]:
            continue
        owner = repo["nameWithOwner"].split("/")[0].lower()
        if owner == USERNAME.lower():
            continue
        if pr["state"] == "CLOSED" and not pr["merged"]:
            continue
        upstream.append(pr)

    # Sort: Merged first, then highest-star repo, then newest PR number
    upstream.sort(
        key=lambda p: (
            0 if p["merged"] else 1,
            -p["repository"]["stargazerCount"],
            -p["number"],
        )
    )
    guard_repo = user_data.get("repository") or {}
    return upstream, guard_repo


def fmt_stars(count: int) -> str:
    if count >= 1000:
        return f"{count / 1000:.1f}k"
    return str(count)


def status_badge(pr: dict) -> str:
    if pr["merged"]:
        return (
            f'<a href="{pr["url"]}">'
            f'<img src="https://img.shields.io/badge/Merged-%23{pr["number"]}-8957E5?style=flat-square" '
            f'alt="Merged #{pr["number"]}" /></a>'
        )
    return (
        f'<a href="{pr["url"]}">'
        f'<img src="https://img.shields.io/badge/Open-%23{pr["number"]}-238636?style=flat-square" '
        f'alt="Open #{pr["number"]}" /></a>'
    )


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").strip()


def build_pr_table(prs: list[dict]) -> str:
    lines = [
        "| Upstream Repository | Contribution | PR & Status |",
        "| :--- | :--- | :---: |",
    ]
    for pr in prs:
        repo_name = pr["repository"]["nameWithOwner"]
        stars = fmt_stars(pr["repository"]["stargazerCount"])
        tag = REPO_CATEGORY.get(repo_name, "Go OSS")
        repo_cell = (
            f"[**{repo_name}**](https://github.com/{repo_name})<br />"
            f"<sub>★ {stars} · {tag}</sub>"
        )
        title_cell = escape_md(pr["title"])
        lines.append(f"| {repo_cell} | {title_cell} | {status_badge(pr)} |")
    return "\n".join(lines)


def render_oss_svg(prs: list[dict], guard_repo: dict, theme: str) -> str:
    dark = theme == "dark"
    bg = "#161B22" if dark else "#FFFFFF"
    border = "#30363D" if dark else "#D0D7DE"
    muted = "#8B949E" if dark else "#57606A"
    sub = "#C9D1D9" if dark else "#24292F"
    blue = "#58A6FF" if dark else "#0969DA"
    green = "#3FB950" if dark else "#1A7F37"
    violet = "#D2A8FF" if dark else "#8250DF"
    amber = "#E3B341" if dark else "#9A6700"
    pill_bg = "#21262D" if dark else "#F3F6FA"

    total_prs = len(prs)
    merged_prs = sum(1 for p in prs if p["merged"])
    open_prs = total_prs - merged_prs

    unique_repos: dict[str, int] = {}
    for p in prs:
        name = p["repository"]["nameWithOwner"]
        unique_repos[name] = p["repository"]["stargazerCount"]

    total_stars = sum(unique_repos.values())
    repo_count = len(unique_repos)

    if merged_prs > 0 and open_prs > 0:
        pr_sub = f"{merged_prs} merged · {open_prs} active open"
    elif merged_prs > 0:
        pr_sub = f"{merged_prs} merged · {repo_count} Go repos"
    else:
        pr_sub = f"{open_prs} active · {repo_count} Go repos"

    stars_label = f"{total_stars / 1000:.1f}k+" if total_stars >= 1000 else str(total_stars)
    star_x = 18 + int(len(stars_label) * 15.5) + 7
    top_repos = sorted(unique_repos.items(), key=lambda kv: -kv[1])[:3]
    reach_sub = " · ".join(
        REPO_SHORT_NAME.get(name, name.split("/")[-1]) for name, _ in top_repos
    ) or "Go Open Source"

    latest_rel = (guard_repo.get("latestRelease") or {}).get("tagName") or "v0.4.0"
    guard_sub = f"0 deps · proxy · {latest_rel}"

    pr_sub_esc = html.escape(pr_sub)
    reach_sub_esc = html.escape(reach_sub)
    guard_sub_esc = html.escape(guard_sub)

    return f"""<svg width="840" height="118" viewBox="0 0 840 118" fill="none" xmlns="http://www.w3.org/2000/svg">
  <!-- Card 1: Upstream PRs -->
  <g transform="translate(0, 0)">
    <rect x="0.5" y="0.5" width="198" height="117" rx="10" fill="{bg}" stroke="{border}"/>
    <rect x="16" y="0.5" width="56" height="3" rx="1.5" fill="{green}"/>
    <text x="18" y="29" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" letter-spacing="0.5">UPSTREAM PRS</text>
    <text x="18" y="67" fill="{green}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="27" font-weight="700">{total_prs} PRs</text>
    <text x="18" y="96" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.2">{pr_sub_esc}</text>
  </g>

  <!-- Card 2: Combined Upstream Reach -->
  <g transform="translate(214, 0)">
    <rect x="0.5" y="0.5" width="198" height="117" rx="10" fill="{bg}" stroke="{border}"/>
    <rect x="16" y="0.5" width="56" height="3" rx="1.5" fill="{amber}"/>
    <text x="18" y="29" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" letter-spacing="0.5">UPSTREAM REACH</text>
    <text x="18" y="67" fill="{amber}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="27" font-weight="700">{stars_label}</text>
    <path d="M12 2.4l2.7 5.5 6.1.9-4.4 4.3 1 6-5.4-2.8-5.4 2.8 1-6-4.4-4.3 6.1-.9L12 2.4z" transform="translate({star_x}, 46) scale(0.95)" fill="{amber}" opacity="0.92"/>
    <text x="18" y="96" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.2">{reach_sub_esc}</text>
  </g>

  <!-- Card 3: Original Go Library -->
  <g transform="translate(428, 0)">
    <rect x="0.5" y="0.5" width="198" height="117" rx="10" fill="{bg}" stroke="{border}"/>
    <rect x="16" y="0.5" width="56" height="3" rx="1.5" fill="{violet}"/>
    <text x="18" y="29" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" letter-spacing="0.5">MCP-GUARD-GO</text>
    <text x="18" y="67" fill="{violet}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="27" font-weight="700">723 ns/op</text>
    <text x="18" y="96" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.2">{guard_sub_esc}</text>
  </g>

  <!-- Card 4: Contribution Focus -->
  <g transform="translate(642, 0)">
    <rect x="0.5" y="0.5" width="197" height="117" rx="10" fill="{bg}" stroke="{border}"/>
    <rect x="16" y="0.5" width="56" height="3" rx="1.5" fill="{blue}"/>
    <text x="18" y="29" fill="{muted}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" letter-spacing="0.5">CORE ECOSYSTEMS</text>
    <rect x="18" y="45" width="76" height="22" rx="5" fill="{pill_bg}"/>
    <text x="56" y="59.5" text-anchor="middle" fill="{sub}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600">CNCF Helm</text>
    <rect x="102" y="45" width="76" height="22" rx="5" fill="{pill_bg}"/>
    <text x="140" y="59.5" text-anchor="middle" fill="{sub}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600">CloudWeGo</text>
    <rect x="18" y="75" width="76" height="22" rx="5" fill="{pill_bg}"/>
    <text x="56" y="89.5" text-anchor="middle" fill="{sub}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600">Google ADK</text>
    <rect x="102" y="75" width="76" height="22" rx="5" fill="{pill_bg}"/>
    <text x="140" y="89.5" text-anchor="middle" fill="{blue}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600">Go MCP</text>
  </g>
</svg>
"""


def update_readme(table_md: str) -> None:
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r"(<!-- OSS-PRS:START -->).*?(<!-- OSS-PRS:END -->)",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise RuntimeError("Missing <!-- OSS-PRS:START --> / <!-- OSS-PRS:END --> markers in README.md")
    updated = pattern.sub(lambda m: f"{m.group(1)}\n{table_md}\n{m.group(2)}", content)
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> int:
    prs, guard_repo = fetch_oss_data()
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "oss-impact-dark.svg").write_text(
        render_oss_svg(prs, guard_repo, "dark"), encoding="utf-8"
    )
    (ASSETS_DIR / "oss-impact-light.svg").write_text(
        render_oss_svg(prs, guard_repo, "light"), encoding="utf-8"
    )
    if README_PATH.exists():
        content = README_PATH.read_text(encoding="utf-8")
        if "<!-- OSS-PRS:START -->" in content:
            update_readme(build_pr_table(prs))
    print(f"Synced {len(prs)} upstream PRs and regenerated OSS impact SVGs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
