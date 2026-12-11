#!/usr/bin/env python3
"""SQL Query Formatter - pretty-print SQL queries for readability.

Uppercases keywords, puts each major clause on its own line, and indents
continuation lines. Works on a query string or a .sql file.
Usage:
    python3 sql_query_formatter.py "select id, name from users where age > 18 order by name"
    python3 sql_query_formatter.py query.sql
Run with no arguments for a built-in demo.
"""

import argparse
import re
import sys

KEYWORDS = ["SELECT", "FROM", "WHERE", "GROUP BY", "ORDER BY", "HAVING",
            "LIMIT", "OFFSET", "JOIN", "LEFT JOIN", "RIGHT JOIN", "INNER JOIN",
            "FULL JOIN", "ON", "AND", "OR", "INSERT INTO", "VALUES", "UPDATE",
            "SET", "DELETE FROM", "UNION", "DISTINCT"]

CLAUSE_STARTERS = {"SELECT", "FROM", "WHERE", "GROUP BY", "ORDER BY", "HAVING",
                   "LIMIT", "OFFSET", "INSERT INTO", "VALUES", "UPDATE", "SET",
                   "DELETE FROM", "UNION"}


def format_sql(query):
    """Format a SQL query string. Returns the formatted query."""
    # Protect string literals so keywords inside quotes are untouched.
    literals = {}

    def stash(match):
        key = f"__STR{len(literals)}__"
        literals[key] = match.group(0)
        return key

    work = re.sub(r"'[^']*'", stash, query)
    work = re.sub(r'"[^"]*"', stash, work)

    work = re.sub(r"\s+", " ", work).strip().rstrip(";")
    for kw in sorted(KEYWORDS, key=len, reverse=True):
        work = re.sub(rf"\b{kw}\b", kw, work, flags=re.IGNORECASE)
    # One clause per line.
    for clause in sorted(CLAUSE_STARTERS, key=len, reverse=True):
        work = re.sub(rf"\b{clause}\b", f"\n{clause}", work)
    # AND / OR on their own indented lines.
    work = re.sub(r"\bAND\b", "\n    AND", work)
    work = re.sub(r"\bOR\b", "\n    OR", work)
    # One column per line inside SELECT.
    lines = []
    for line in work.split("\n"):
        stripped = line.strip()
        if stripped.startswith("SELECT"):
            rest = stripped[len("SELECT"):].strip()
            if "," in rest:
                lines.append("SELECT")
                for col in rest.split(","):
                    lines.append(f"    {col.strip()},")
                lines[-1] = lines[-1].rstrip(",")
                continue
        lines.append(f"    {stripped}" if stripped.startswith(("AND", "OR")) else stripped)
    out = "\n".join(lines)
    for key, value in literals.items():
        out = out.replace(key, value)
    return out + ";"


def demo():
    print("SQL Query Formatter - Demo")
    print("=" * 40)
    q = "select id, name, email from users where age > 18 and country = 'India' order by name limit 10"
    print("Before:\n" + q + "\n")
    print("After:\n" + format_sql(q))


def main():
    parser = argparse.ArgumentParser(description="Pretty-print a SQL query.")
    parser.add_argument("query", nargs="?", help="SQL query string, or a path to a .sql file")
    args = parser.parse_args()

    if not args.query:
        demo()
        return
    text = args.query
    if args.query.lower().endswith(".sql"):
        try:
            with open(args.query, encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Error: file not found: {args.query}")
            raise SystemExit(1)
    print(format_sql(text))


if __name__ == "__main__":
    main()
