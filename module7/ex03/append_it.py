#!/usr/bin/env python3
import sys


def main():
    if len(sys.argv) < 2:
        print("none")
    else:
        for arg in sys.argv[1:]:
            if len(arg) >= 3 and arg.find("ism", len(arg) - 3) != -1:
                continue
            else:
                print(arg + "ism")


if __name__ == "__main__":
    main()
