#!/bin/bash

# Setup script to install git hooks
# Run this after cloning the repository

HOOKS_DIR=".githooks"
GIT_HOOKS_DIR=".git/hooks"

echo "Installing git hooks..."

# Configure git to use .githooks directory
git config core.hooksPath "$HOOKS_DIR"

# Make all hooks executable
chmod +x "$HOOKS_DIR"/*

echo "Git hooks installed successfully!"
echo "Hooks will now run automatically on git operations."