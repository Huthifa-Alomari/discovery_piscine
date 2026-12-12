#!/usr/bin/env python3
import sys

if len(sys.argv) == 3 and sys.argv[1]:
    key = sys.argv[1]
    text = sys.argv[2]
    key_len = len(key)
    count = 0
    i = 0
    while i <= len(text) - key_len:
        if text[i:i + key_len] == key:
            count += 1
            i += key_len
        else:
            i += 1
    if count > 0:
        print(count)
    else:
        print("none")
else:
    print("none")
