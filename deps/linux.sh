#!/bin/sh
# Installs baroquen's dependencies (python and pandoc) with the system package manager.
set -e

install() {
    if command -v apt-get > /dev/null; then
        sudo apt-get update && sudo apt-get install -y "$@"
    elif command -v dnf > /dev/null; then
        sudo dnf install -y "$@"
    elif command -v pacman > /dev/null; then
        sudo pacman -S --needed --noconfirm "$@"
    elif command -v zypper > /dev/null; then
        sudo zypper install -y "$@"
    else
        echo "no supported package manager found (apt, dnf, pacman, zypper), install $* manually"
        exit 1
    fi
}

if command -v python3 > /dev/null; then
    echo "python already installed"
else
    # arch names the package "python", everyone else "python3"
    if command -v pacman > /dev/null; then install python; else install python3; fi
fi

if command -v pandoc > /dev/null; then
    echo "pandoc already installed"
else
    # arch packages the pandoc binary as "pandoc-cli"
    if command -v pacman > /dev/null; then install pandoc-cli; else install pandoc; fi
fi
