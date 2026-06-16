#!/usr/bin/env python3
"""Create GitHub repo and push seo-automation project."""
import subprocess, os, json

TOKEN = os.environ["GH_TOKEN"]
REPO_NAME = "seo-automation"
DESC = "SEO automation tools for Google Search Console, IndexNow, and traffic monitoring"

def run(cmd, capture=True):
    result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    print(f"$ {cmd}")
    if result.stdout:
        print(result.stdout[:2000])
    if result.returncode != 0:
        print(f"  -> exit {result.returncode}: {result.stderr[:500]}")
    return result

# 1. Create repo on GitHub
print("=== Creating GitHub repo ===")
headers = f"Authorization: Bearer {TOKEN}"
r = run(f"""curl -s -X POST \
  -H "{headers}" \
  -H "Accept: application/vnd.github+json" \
  -H "Content-Type: application/json" \
  https://api.github.com/user/repos \
  -d '{{"name":"{REPO_NAME}","description":"{DESC}","private":false,"auto_init":false}}' """)

if r.returncode != 0:
    print("FAILED to create repo")
    exit(1)

# Parse response to get the clone URL
try:
    data = json.loads(r.stdout)
    clone_url = data.get("clone_url", "")
    print(f"Repo created: {clone_url}")
except:
    print(f"Response: {r.stdout[:1000]}")
    # Might already exist
    clone_url = f"https://github.com/wangxujun0516/{REPO_NAME}.git"
    print(f"Assuming: {clone_url}")

# 2. Init git, add, commit, push
os.chdir("D:/Projects/seo-automation")
run("git init")
run("git add -A")
run('git commit -m "Initial commit: SEO automation tools"')

# Use token in remote URL
remote_url = clone_url.replace("https://", f"https://wangxujun0516:{TOKEN}@")
run(f"git remote add origin {remote_url}")
run("git branch -M main")
run("git push -u origin main")

print("\n=== DONE ===")
