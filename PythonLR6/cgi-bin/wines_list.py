#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import cgi
import cgitb
import sys
import html
import os
import urllib.parse

cgitb.enable()

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8")
print()

params = urllib.parse.parse_qs(os.environ.get("QUERY_STRING", ""))
message = ""
if params.get("added"):
    message = "Wine was successfully added."
if params.get("deleted"):
    message = "Wine was successfully deleted."

try:
    DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'winemaking.db'))
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")
    cur.execute("""
        SELECT W.id, W.name, V.name, G.name, W.year, 
               COALESCE(W.alcohol_percent, ''), 
               COALESCE(W.volume_liters, ''), 
               COALESCE(W.price, '')
        FROM Wines W
        JOIN Vineyards V ON W.vineyard_id = V.id
        JOIN GrapeVarieties G ON W.variety_id = G.id
        ORDER BY W.id DESC;
    """)
    rows = cur.fetchall()
except Exception as e:
    print(f"<p>Error: {html.escape(str(e))}</p>")
    sys.exit(0)
finally:
    conn.close()

print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Wines List</title>
<style>
  body {{ font-family: system-ui, 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #fafafa; padding: 20px; max-width: 900px; margin: auto; }}
  table {{ width: 100%; border-collapse: collapse; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 4px rgb(0 0 0 / 0.1); }}
  th, td {{ padding: 10px; border-bottom: 1px solid #ddd; text-align: left; }}
  th {{ background: #f0f0f0; font-weight: 700; }}
  tr:hover td {{ background: #f9f9f9; }}
  .btn-delete {{ background-color: #b71c1c; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; }}
  .btn-delete:hover {{ background-color: #ef5350; }}
  .message {{ background: #d4edda; color: #155724; padding: 10px; border-radius: 8px; margin-bottom: 20px; }}
  a {{ color: #2962ff; text-decoration: none; font-weight: 600; }}
  a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<h2>Wines List</h2>
{f'<div class="message">{html.escape(message)}</div>' if message else ''}
<a href="/forms/add_wine.html">Add New Wine</a>
<table>
<thead>
<tr>
  <th>ID</th><th>Name</th><th>Vineyard</th><th>Grape Variety</th><th>Year</th><th>Alcohol %</th><th>Volume (L)</th><th>Price ($)</th><th></th>
</tr>
</thead>
<tbody>
""")

for rid, name, vineyard, variety, year, alc, vol, prc in rows:
    print(f"""
<tr>
  <td>{rid}</td>
  <td>{html.escape(name)}</td>
  <td>{html.escape(vineyard)}</td>
  <td>{html.escape(variety)}</td>
  <td>{year}</td>
  <td>{alc}</td>
  <td>{vol}</td>
  <td>{prc}</td>
  <td>
    <form method="post" action="/cgi-bin/delete_wine.py" onsubmit="return confirm('Delete wine &quot;{html.escape(name)}&quot;?');">
      <input type="hidden" name="id" value="{rid}">
      <button class="btn-delete" type="submit">Delete</button>
    </form>
  </td>
</tr>
""")

print("""
</tbody></table>
</body>
</html>
""")
