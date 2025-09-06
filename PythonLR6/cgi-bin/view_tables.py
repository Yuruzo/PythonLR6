#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3, sys, html

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8")
print()


def print_table(title, columns, rows):
    print(f"<h2>{html.escape(title)}</h2>")
    print("<table border='1' cellspacing='0' cellpadding='6'>")
    print("<thead><tr>")
    for col in columns:
        print(f"<th>{html.escape(col)}</th>")
    print("</tr></thead><tbody>")
    for row in rows:
        print("<tr>")
        for cell in row:
            val = '' if cell is None else str(cell)
            print(f"<td>{html.escape(val)}</td>")
        print("</tr>")
    print("</tbody></table>")


def main():
    print("""
    <!DOCTYPE html>
    <html lang="en">
    <head><meta charset="utf-8"><title>Database Tables</title>
    <style>
    body { font-family: system-ui, Arial, sans-serif; background:#fafafa; padding:20px; max-width: 1100px; margin: auto;}
    table { background: white; border-collapse: collapse; border-radius: 8px; box-shadow: 0 1px 5px #ccc; margin-bottom: 32px; width: 100%; }
    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
    th { background: #f5f5f5; font-weight: 700; }
    </style>
    </head>
    <body>
    <h1>Database Tables View</h1>
    <nav>
      <a href="/forms/add_wine.html">Add New Wine</a> |
      <a href="/cgi-bin/wines_list.py">Wines List</a>
    </nav>
    """)

    tables = ["Vineyards", "GrapeVarieties", "Wines", "ProductionBatches"]

    try:
        conn = sqlite3.connect('../winemaking.db')
        cur = conn.cursor()
        for tbl in tables:
            cur.execute(f"SELECT * FROM {tbl}")
            cols = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            print_table(tbl, cols, rows)
        conn.close()
    except Exception as e:
        print(f"<p>Error: {html.escape(str(e))}</p>")

    print("</body></html>")


if __name__ == "__main__":
    main()
