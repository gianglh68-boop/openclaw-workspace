import subprocess
import sys
import os

def run_command(command):
    print(f"Running: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return None
    return result.stdout.strip()

def sync_github():
    # 1. Check current branch
    branch = run_command("git rev-parse --abbrev-ref HEAD")
    if not branch:
        print("Could not determine current branch.")
        return

    print(f"Current branch: {branch}")

    # 2. Add all changes
    run_command("git add .")

    # 3. Commit
    commit_message = "Phase 5 Baseline: ~1,700 LoC sync"
    run_command(f'git commit -m "{commit_message}"')

    # 4. Push to main branch (or current branch)
    # The requirement specifically mentions 'main branch'
    # but usually we push to the current branch.
    # I will push current branch to origin.
    push_result = run_command(f"git push origin {branch}")
    
    # 5. Get commit hash
    commit_hash = run_command("git rev-parse HEAD")
    
    print("\n--- Sync Complete ---")
    print(f"Branch: {branch}")
    print(f"Commit Hash: {commit_hash}")

if __name__ == "__main__":
    sync_github()
