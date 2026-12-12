#!/bin/sh
# Installs baroquen's dependencies (python and pandoc) with homebrew.
set -e

if ! command -v brew > /dev/null; then
    echo "homebrew not found, install it from https://brew.sh first"
    exit 1
fi

if command -v python3 > /dev/null; then
    echo "python already installed"
else
    brew install python
fi

if command -v pandoc > /dev/null; then
    echo "pandoc already installed"
else
    brew install pandoc
fi
