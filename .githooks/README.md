# Git Hooks

This directory contains git hooks that enforce code quality and workflow policies.

## Setup

After cloning this repository, run the setup script to install hooks:

```bash
./.githooks/setup-hooks.sh
```

Or manually configure git to use this hooks directory:

```bash
git config core.hooksPath .githooks
```

## Available Hooks

### pre-push

**Purpose:** Prevents direct pushes to the `main` branch

**Enforces:** Pull request workflow for all changes to main

**What it does:**
- Blocks any attempt to push directly to the main branch
- Reminds developers to use feature branches and pull requests
- Ensures all code goes through review before merging

**To bypass (not recommended):**
```bash
git push --no-verify
```

Note: Bypassing hooks defeats the purpose of code review and branch protection.

## Adding New Hooks

1. Create a new hook file in `.githooks/`
2. Make it executable: `chmod +x .githooks/hook-name`
3. Document it in this README
4. Commit the hook file

## Testing Hooks

To test the pre-push hook:

```bash
# This should be blocked
git checkout main
git push

# This should work
git checkout -b test-branch
git push -u origin test-branch
```