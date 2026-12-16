#!/usr/bin/env bash

if [ "$#" -ne 1 ] || [ -z "$1" ]; then
    echo "Usage: bash hello.sh <name>" >&2
    exit 1
fi

printf 'Hello %s, right now the time is %s\n' "$1" "$(date '+%Y-%m-%d %H:%M:%S %Z (%z)')"
