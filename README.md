# SQL Query Formatter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Pretty-print SQL queries with uppercased keywords, one clause per line and indented conditions.

## Features

- Uppercases SQL keywords
- One clause per line (SELECT, FROM, WHERE, ORDER BY...)
- AND / OR conditions on their own indented lines
- String literals are left untouched

## How to Run

```bash
python3 sql_query_formatter.py
```

Or with arguments:

```bash
python3 sql_query_formatter.py "select id, name from users where age > 18 order by name"
```

No extra packages needed - Python standard library only.

## Example Output

```
SELECT
    id,
    name
FROM users
WHERE age > 18
ORDER BY name;
```

## Author

**Shabd Vyas** - Junior AI Engineer
