#!/bin/bash

cd /home/runner/src

# Check if "venv" exists in the current directory.
if [ -d "venv" ]; then
    echo "Found venv in the current directory. Removing it..."
    rm -rf "venv"
fi

# Check if "venv" exists in the /var/tmp/deps directory.
if [ -d "/var/tmp/deps/venv" ]; then
    echo "Found venv in /var/tmp/deps. Moving it to the current directory..."
    mv "/var/tmp/deps/venv" .
else
    echo "Error: venv folder not found in /var/tmp/deps." >&2
    exit 1
fi

# Check if "node_modules" exists in the current directory.
if [ -d "node_modules" ]; then
    echo "Found node_modules in the current directory. Removing it..."
    rm -rf "node_modules"
fi

# Check if "node_modules" exists in the /var/tmp/deps directory.
if [ -d "/var/tmp/deps/node_modules" ]; then
    echo "Found node_modules in /var/tmp/deps. Moving it to the current directory..."
    mv "/var/tmp/deps/node_modules" .
else
    echo "Error: node_modules folder not found in /var/tmp/deps." >&2
    exit 1
fi

exec /bin/bash --rcfile <(echo "source ~/.bashrc; source venv/bin/activate")

