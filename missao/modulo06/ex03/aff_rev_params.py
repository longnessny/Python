#!/usr/bin/env python3
import sys

arg = sys.argv[1:]
arg_invertido = arg[::-1]
if len(arg) < 2:
    print("none")
else:
    print(f"\n".join(arg_invertido))