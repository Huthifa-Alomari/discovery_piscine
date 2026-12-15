#!/usr/bin/env python3
import sys


def main():
    if len(sys.argv) != 2:
        print("none")
    else:
        count = 0
        for c in sys.argv[1]:
            if c == "z":
                count += 1
        if count > 0:
            print("z" * count)
        else:
            print("none")


if __name__ == "__main__":
    main()
