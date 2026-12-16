#!/usr/bin/env python3

import sys
from datetime import datetime

if len(sys.argv) != 2 or not sys.argv[1]:
    print("Usage: python3 hello.py <name>", file=sys.stderr)
    sys.exit(1)

name = sys.argv[1]
current_time = datetime.now().astimezone()
print(f"Hello {name}, right now the time is {current_time:%Y-%m-%d %H:%M:%S %Z (%z)}")
