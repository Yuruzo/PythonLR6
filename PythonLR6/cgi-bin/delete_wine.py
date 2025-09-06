#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import sys
import html

try:
    import legacy_cgi as cgi  # Для Python 3.13+
except ImportError:
    import cgi

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8")
print()

form = cgi.FieldStorage()
wine_id = form.getfirst("id", "").strip()

# Для отладки — раскомментировать 2 строки ниже, чтобы проверить параметр id:
# print("Content-Type: text/plain\n")
# print(f"Received id: {wine_id}")
# sys.exit(0)

def show_message(message, success=True):
    status_class = "success" if success else "error"
    print(f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <title>Delete Wine</title>
        <style>
            body {{
                font-family: system-ui, Segoe UI, Arial, sans-serif;
                background: #fafafa;
                color: #333;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }}
            .container {{
                background: white;
                padding: 32px 44px;
                border-radius: 12px;
                box-shadow: 0 2px 8px rgb(0 0 0 / 0.1);
                text-align: center;
            }}
            .success {{
                color: #2e7d32;
            }}
            .error {{
                color: #c62828;
            }}
            a.button {{
                display: inline-block; margin-top: 22px; padding: 10px 24px; background-color: #2b7a0b; color: white;
                text-decoration: none; border-radius: 8px; font-weight: 700; transition: background-color 0.25s;
            }}
            a.button:hover {{ background-color: #215d08; }}
        </style>
        <meta http-equiv="refresh" content="3; URL='/cgi-bin/wines_list.py?deleted=1'">
    </head>
    <body>
        <div class="container">
            <h2 class="{status_class}">{html.escape(message)}</h2>
            <a class="button" href="/cgi-bin/wines_list.py">Back to Wines List</a>
        </div>
    </body>
    </html>
    """)
    sys.exit(0)

if not wine_id.isdigit():
    show_message("Invalid or missing wine ID.", success=False)

try:
    DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'winemaking.db'))
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")
    cur.execute("DELETE FROM Wines WHERE id = ?", (int(wine_id),))
    if cur.rowcount == 0:
        show_message("No wine found with this ID to delete.", success=False)
    conn.commit()
    conn.close()
    show_message("Wine deleted successfully.", success=True)
except Exception as e:
    show_message(f"Error deleting wine: {str(e)}", success=False)
