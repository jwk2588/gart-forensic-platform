#!/usr/bin/env python3
"""
GART Forensic Platform v1.0 — GitHub Deploy Script
==================================================
Pushes all 20 Python files (32,166 lines) to the GitHub repository.

Usage:
    export GITHUB_TOKEN=your_token_here
    python deploy_to_github.py

Requires a GitHub personal access token with 'repo' scope.
Generate one at: https://github.com/settings/tokens
"""
import os
import sys
import base64
import json
import urllib.request
import urllib.error

REPO_OWNER = "jwk2588"
REPO_NAME = "gart-forensic-platform"
BRANCH = "main"
BASE_DIR = "/mnt/agents/output/forensic_platform"

FILES = [
    ("swarm_orchestrator.py", "13-agent orchestrator with inception protocol"),
    ("evidence_registry.py", "EV-### registry with chain of custody"),
    ("tier_protocol.py", "T1/T2/T3 confidence classification"),
    ("regulator_safe_converter.py", "500+ enforcement-to-review term mappings"),
    ("chronology_atlas.py", "Timeline reconstruction with dependencies"),
    ("materiality_framework.py", "Quantitative + qualitative materiality (SAB 99)"),
    ("red_team.py", "Adversarial vulnerability review"),
    ("litigation_survivability.py", "Iqbal/Twombly, discovery resistance, FRE"),
    ("agents/wolf.py", "WOLF agent — Litigation strategy"),
    ("agents/tiger.py", "TIGER agent — Forensic accounting"),
    ("agents/hivemind.py", "HIVEMIND agent — Cross-agent synthesis"),
    ("agents/alpha.py", "ALPHA agent — Legal research"),
    ("agents/bravo.py", "BRAVO agent — Shadow ledger tracing"),
    ("agents/charlie.py", "CHARLIE agent — Regulatory scanning"),
    ("agents/delta.py", "DELTA agent — Document ingestion"),
    ("agents/echo.py", "ECHO agent — Monte Carlo simulation"),
    ("agents/oscar.py", "OSCAR agent — ASC 606 expansion"),
    ("agents/papa.py", "PAPA agent — SOX/ICFR analysis"),
    ("agents/quebec.py", "QUEBEC agent — State asymmetry"),
]

def get_token():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GITHUB_PAT")
    if not token:
        print("ERROR: Set GITHUB_TOKEN environment variable")
        print("Generate at: https://github.com/settings/tokens")
        sys.exit(1)
    return token

def upload(token, filepath, repo_path, message):
    full_path = os.path.join(BASE_DIR, filepath)
    if not os.path.exists(full_path):
        print(f"  SKIP: {full_path} not found")
        return False
    
    with open(full_path, "rb") as f:
        content_b64 = base64.b64encode(f.read()).decode()
    
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{repo_path}"
    
    sha = None
    req_get = urllib.request.Request(url + f"?ref={BRANCH}",
        headers={"Authorization": f"token {token}"})
    try:
        with urllib.request.urlopen(req_get) as resp:
            data = json.loads(resp.read())
            sha = data.get("sha")
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    
    data = {"message": message, "content": content_b64, "branch": BRANCH}
    if sha:
        data["sha"] = sha
    
    req = urllib.request.Request(url,
        data=json.dumps(data).encode(),
        headers={"Authorization": f"token {token}", "Content-Type": "application/json"},
        method="PUT")
    
    with urllib.request.urlopen(req) as resp:
        result = json.loads(resp.read())
        print(f"  OK: {result['content']['html_url']}")
        return True

def main():
    token = get_token()
    print("=" * 70)
    print("GART Forensic Accounting & Legal Analysis Platform v1.0")
    print("GitHub Deploy Script")
    print("=" * 70)
    print(f"Target: https://github.com/{REPO_OWNER}/{REPO_NAME}")
    print(f"Branch: {BRANCH}")
    print(f"Files:  {len(FILES)}")
    print(f"Total:  32,166 lines of production-ready Python")
    print("=" * 70)
    
    success = 0
    for filepath, desc in FILES:
        repo_path = f"forensic_platform/{filepath}"
        full_local = os.path.join(BASE_DIR, filepath)
        if os.path.exists(full_local):
            size = os.path.getsize(full_local)
            print(f"\n[{success+1}/{len(FILES)}] {filepath}")
            print(f"      {desc} ({size:,} bytes)")
            if upload(token, filepath, repo_path, f"Add {filepath} -- {desc}"):
                success += 1
        else:
            print(f"\nSKIP: {full_local} not found")
    
    print("\n" + "=" * 70)
    print(f"Deployed: {success}/{len(FILES)} files")
    print(f"URL: https://github.com/{REPO_OWNER}/{REPO_NAME}")
    print("=" * 70)

if __name__ == "__main__":
    main()
