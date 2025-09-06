import sqlite3, json, os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'winemaking.db')
conn = sqlite3.connect(DB_PATH)

cur = conn.cursor()

cur.executescript("""
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Vineyards (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    location TEXT,
    area_hectares REAL
);

CREATE TABLE IF NOT EXISTS GrapeVarieties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    color TEXT CHECK(color IN ('white','red','rose')) NOT NULL
);

CREATE TABLE IF NOT EXISTS Wines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    vineyard_id INTEGER NOT NULL,
    variety_id INTEGER NOT NULL,
    year INTEGER NOT NULL,
    alcohol_percent REAL,
    volume_liters REAL,
    price REAL,
    FOREIGN KEY(vineyard_id) REFERENCES Vineyards(id) ON DELETE CASCADE,
    FOREIGN KEY(variety_id) REFERENCES GrapeVarieties(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS ProductionBatches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    wine_id INTEGER NOT NULL,
    batch_code TEXT NOT NULL,
    produced_date TEXT NOT NULL,
    liters REAL NOT NULL,
    FOREIGN KEY(wine_id) REFERENCES Wines(id) ON DELETE CASCADE
);
""")

cur.execute("SELECT COUNT(*) FROM Vineyards")
if cur.fetchone()[0] == 0:
    cur.executescript("""
    INSERT INTO Vineyards (name, location, area_hectares) VALUES
    ('Sunny Slope', 'South Valley', 12.5),
    ('Old Oak Estate', 'North Hills', 8.3),
    ('Riverside Domain', 'East River', 15.0);

    INSERT INTO GrapeVarieties (name, color) VALUES
    ('Chardonnay','white'),
    ('Sauvignon Blanc','white'),
    ('Merlot','red'),
    ('Cabernet Sauvignon','red'),
    ('Pinot Noir','red'),
    ('Grenache','red');

    INSERT INTO Wines (name, vineyard_id, variety_id, year, alcohol_percent, volume_liters, price) VALUES
    ('Sunrise Chardonnay', 1, 1, 2021, 13.5, 1200, 12.5),
    ('River Sauvignon', 3, 2, 2022, 12.8, 800, 11.0),
    ('Oak Merlot Reserve', 2, 3, 2019, 14.2, 600, 20.0),
    ('Valley Cabernet', 1, 4, 2020, 14.5, 400, 25.0),
    ('Noir Elegance', 2, 5, 2021, 13.0, 300, 30.0);

    INSERT INTO ProductionBatches (wine_id, batch_code, produced_date, liters) VALUES
    (1,'S21-001','2021-09-10',500),
    (1,'S21-002','2021-10-05',700),
    (2,'R22-001','2022-08-20',800),
    (3,'O19-001','2019-11-15',600),
    (4,'V20-001','2020-09-30',400),
    (5,'N21-001','2021-10-12',300);
    """)

conn.commit()
conn.close()
print("Database initialized and populated with sample data.")
