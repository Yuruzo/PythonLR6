#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import html

try:
    import legacy_cgi as cgi  # Для Python 3.13+, иначе просто import cgi
except ImportError:
    import cgi

cgitb_enabled = False
try:
    import cgitb
    if cgitb_enabled:
        cgitb.enable()
except ImportError:
    pass

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8")
print()

form = cgi.FieldStorage()

def error_page(message):
    print(f"""
    <!DOCTYPE html>
    <html lang="en">
    <head><meta charset="UTF-8"><title>Error</title>
    <style>
        body {{ font-family: system-ui, Arial, sans-serif; background: #f8d7da; color: #721c24; padding: 40px; max-width: 600px; margin: auto; }}
        .error-box {{ border: 1px solid #f5c6cb; background: #f8d7da; border-radius: 10px; padding: 20px; }}
        a {{ color: #721c24; text-decoration: underline; font-weight: bold; }}
    </style>
    </head>
    <body>
      <div class="error-box">{html.escape(message)}</div>
      <p><a href="/forms/add_wine.html">Back to Add Wine Form</a></p>
    </body>
    </html>
    """)
    sys.exit(0)

name = form.getfirst("name", "").strip()
vineyard_id = form.getfirst("vineyard_id", "").strip()
variety_id = form.getfirst("variety_id", "").strip()
year = form.getfirst("year", "").strip()
alcohol_percent = form.getfirst("alcohol_percent", "").strip()
volume_liters = form.getfirst("volume_liters", "").strip()
price = form.getfirst("price", "").strip()

# Проверка обязательных полей
if not name:
    error_page("Wine name is required.")
if not (vineyard_id.isdigit() and variety_id.isdigit() and year.isdigit()):
    error_page("Vineyard, grape variety and year must be selected correctly.")

def to_float_safe(value):
    try:
        return float(value)
    except:
        return None

alc = to_float_safe(alcohol_percent)
vol = to_float_safe(volume_liters)
prc = to_float_safe(price)

try:
    DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'winemaking.db'))
    import sqlite3
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")
    cur.execute("""
        INSERT INTO Wines
        (name, vineyard_id, variety_id, year, alcohol_percent, volume_liters, price)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, int(vineyard_id), int(variety_id), int(year), alc, vol, prc))
    conn.commit()
except Exception as e:
    error_page(f"Database error: {e}")
finally:
    conn.close()

# Редирект на список вин с fallback HTML
print("Status: 303 See Other")
print("Location: /cgi-bin/wines_list.py?added=1")
print("Content-Type: text/html; charset=utf-8\n")
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Redirecting...</title>
<meta http-equiv="refresh" content="0;url=/cgi-bin/wines_list.py?added=1">
</head>
<body>
<p>If you are not redirected automatically, <a href="/cgi-bin/wines_list.py?added=1">click here</a>.</p>
</body>
</html>
""")
