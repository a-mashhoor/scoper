#!/usr/bin/env python3

"""
Convert a list of URL patterns to Burp Suite Advanced Scope regex rules.

Output formats:
  (default)  : one host regex per line (for the Host field)
  --tsv      : tab‑separated values (Protocol, Host, Port, File) with a commented header
  --verbose  : human‑readable output with explanations
  again I am the humple author: Arshia Mashhoor
  github: https://github.com/a-mashhoor/scoper
"""

import re
import sys
import argparse
from urllib.parse import urlparse


def convert_line(line, for_tsv=False):
    """Convert a single input line to one or more rule dictionaries.
    If for_tsv is True, returns a list of rule dicts (with all four fields).
    Otherwise, returns a list of host regex strings (for simple output).
    """
    line = line.strip()
    if not line or line.startswith("#"):
        return []

    rules = []

    if line.startswith(("http://", "https://")):
        parsed = urlparse(line)
        host = parsed.netloc
        path = parsed.path or "/"

        host_regex = host.replace(".", r"\.")
        path_regex = re.escape(path) if path != "/" else ".*"
        if for_tsv:
            rules.append(
                {
                    "protocol": "^https?$",
                    "host": f"^{host_regex}$",
                    "port": "^80$|^443$|^$",
                    "file": f"^{path_regex}.*",
                }
            )
        else:
            rules.append(f"^{host_regex}$")

    elif line.startswith("*."):
        domain_part = line[2:]  # after *.
        domain_regex = domain_part.replace(".", r"\.")
        host_regex = f"^.*\\.{domain_regex}$"
        if for_tsv:
            rules.append(
                {
                    "protocol": "^https?$",
                    "host": host_regex,
                    "port": "^80$|^443$|^$",
                    "file": ".*",
                }
            )
        else:
            rules.append(host_regex)

    elif "\\" in line and line.startswith("*"):
        host_regex = ".*" + line[1:]  # replace * with .*
        if not host_regex.startswith("^"):
            host_regex = f"^{host_regex}$"
        if for_tsv:
            rules.append(
                {
                    "protocol": "^https?$",
                    "host": host_regex,
                    "port": "^80$|^443$|^$",
                    "file": ".*",
                }
            )
        else:
            rules.append(host_regex)

    else:
        domain_regex = line.replace(".", r"\.")
        if for_tsv:
            rules.append(
                {
                    "protocol": "^https?$",
                    "host": f"^.*\\.{domain_regex}$",
                    "port": "^80$|^443$|^$",
                    "file": ".*",
                }
            )
        else:
            rules.append(f"^.*\\.{domain_regex}$")

    return rules


def main():
    parser = argparse.ArgumentParser(
        description="Convert scope list to Burp Advanced Scope regex rules."
    )
    parser.add_argument("input_file", help="Text file with one target per line")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--tsv",
        action="store_true",
        help="Output tab‑separated values (Protocol, Host, Port, File)",
    )
    group.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Print human‑readable output with explanations",
    )
    args = parser.parse_args()

    try:
        with open(args.input_file, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found.", file=sys.stderr)
        sys.exit(1)

    if args.verbose:
        print("# Burp Suite Advanced Scope Rules (Verbose)")
        print(
            "# Copy and paste each section into a new scope item (Target > Scope > Advanced).\n"
        )
        for line in lines:
            rules = convert_line(line, for_tsv=True)
            if not rules:
                continue
            print(f"# Input: {line.strip()}")
            for rule in rules:
                print(f"Protocol: {rule['protocol']}")
                print(f"Host: {rule['host']}")
                print(f"Port: {rule['port']}")
                print(f"File: {rule['file']}")
                print("-" * 30)
            print()
    elif args.tsv:
        # TSV
        print("#Protocol\tHost\tPort\tFile")
        for line in lines:
            rules = convert_line(line, for_tsv=True)
            for rule in rules:
                print(
                    f"{rule['protocol']}\t{rule['host']}\t{rule['port']}\t{rule['file']}"
                )
    else:
        for line in lines:
            host_regexes = convert_line(line, for_tsv=False)
            for hr in host_regexes:
                print(hr)


if __name__ == "__main__":
    main()
