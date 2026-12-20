#!/usr/bin/env python3
"""Generate the toolkit-lab/ practice folder used in Part I (deterministic).

Usage: python3 make_toolkit_lab.py [DEST]   (default: ./toolkit-lab)
"""
import json, os, random, sys
from datetime import datetime, timedelta

dest = sys.argv[1] if len(sys.argv) > 1 else "toolkit-lab"
rnd = random.Random(42)
os.makedirs(dest, exist_ok=True)
w = lambda p, s: (os.makedirs(os.path.dirname(os.path.join(dest, p)) or dest, exist_ok=True), open(os.path.join(dest, p), "w").write(s))

ips = [f"192.168.1.{n}" for n in (10, 11, 12, 15, 20, 23, 42, 77)] + ["10.0.0.5", "10.0.0.8", "203.0.113.9", "198.51.100.23"]
ip_weights = [30, 12, 9, 6, 15, 4, 20, 3, 8, 5, 25, 2]
paths = ["/", "/login", "/notes", "/notes/1", "/notes/2", "/api/health", "/static/app.js", "/static/style.css", "/admin", "/favicon.ico"]
path_w = [20, 8, 25, 6, 5, 15, 7, 7, 2, 5]
agents = ["Mozilla/5.0 (X11; Linux x86_64)", "curl/8.5.0", "Mozilla/5.0 (Macintosh)", "python-httpx/0.28"]

for day in range(1, 8):
    d = datetime(2026, 10, day, 0, 0, 0)
    lines = []
    for _ in range(rnd.randint(180, 260)):
        d += timedelta(seconds=rnd.randint(30, 600))
        ip = rnd.choices(ips, ip_weights)[0]
        path = rnd.choices(paths, path_w)[0]
        method = "POST" if path == "/login" and rnd.random() < 0.6 else ("POST" if path == "/notes" and rnd.random() < 0.3 else "GET")
        status = rnd.choices([200, 201, 301, 304, 404, 500], [70, 5, 3, 8, 10, 4])[0]
        if path == "/admin": status = rnd.choice([401, 403])
        if path == "/favicon.ico": status = 404
        size = 0 if status in (304,) else rnd.randint(120, 9000)
        lines.append(f'{ip} - - [{d:%d/%b/%Y:%H:%M:%S} +0000] "{method} {path} HTTP/1.1" {status} {size} "-" "{rnd.choice(agents)}"')
    w(f"logs/access-2026-10-{day:02d}.log", "\n".join(lines) + "\n")

    app = []
    t = datetime(2026, 10, day, 6, 0, 0)
    msgs = [("INFO", "Started devnotes worker pid={}"), ("INFO", "GET /notes completed in {}ms"),
            ("INFO", "User login ok user_id={}"), ("WARNING", "Slow query took {}ms"),
            ("WARNING", "Disk usage at {}%"), ("ERROR", "Database connection refused (attempt {})"),
            ("ERROR", "Timeout calling payments-api after {}s"), ("DEBUG", "Cache hit ratio {}%")]
    for _ in range(rnd.randint(60, 90)):
        t += timedelta(seconds=rnd.randint(20, 900))
        lvl, m = rnd.choices(msgs, [6, 30, 12, 6, 2, 3, 2, 8])[0]
        app.append(f"{t:%Y-%m-%d %H:%M:%S} {lvl:<7} {m.format(rnd.randint(1, 99))}")
    w(f"logs/app-2026-10-{day:02d}.log", "\n".join(app) + "\n")

first = ["Amira", "Ben", "Chen", "Dara", "Eli", "Fatima", "Gus", "Hana", "Ivan", "Jo", "Kai", "Lena", "Mo", "Nina", "Omar", "Priya", "Quinn", "Rosa", "Sam", "Tariq"]
cities = ["Toronto", "Cairo", "Berlin", "Austin", "Lagos", "Tokyo", "Lima", "Oslo"]
rows = ["id,name,email,city,signup_date,plan"]
for i, n in enumerate(first, 1):
    rows.append(f"{i},{n},{n.lower()}@example.com,{rnd.choice(cities)},2026-{rnd.randint(1,10):02d}-{rnd.randint(1,28):02d},{rnd.choice(['free','free','pro','team'])}")
w("data/users.csv", "\n".join(rows) + "\n")
products = [("keyboard", 79), ("mouse", 25), ("monitor", 249), ("usb-hub", 19), ("webcam", 59), ("headset", 89)]
rows = ["date,product,quantity,unit_price,region"]
for _ in range(60):
    p, price = rnd.choice(products)
    rows.append(f"2026-10-{rnd.randint(1,31):02d},{p},{rnd.randint(1,5)},{price},{rnd.choice(['north','south','east','west'])}")
w("data/sales.csv", "\n".join(rows) + "\n")

w("config/app.conf", "# devnotes configuration\nhost = 0.0.0.0\nport = 8000\ndebug = false\nlog_level = info\ndatabase_url = sqlite:///devnotes.db\nmax_notes_per_user = 500\n")
w("config/settings.json", json.dumps({"app": "devnotes", "version": "0.1.0", "features": {"search": True, "export": False}, "allowed_hosts": ["localhost", "127.0.0.1"]}, indent=2) + "\n")
w("config/.env.example", "DATABASE_URL=postgresql+psycopg://postgres:secret@localhost:5432/devnotes\nSECRET_KEY=change-me\nDEBUG=false\n")

w("src/main.py", '"""Entry point for the sample app."""\nfrom utils import slugify\n\n\ndef main():\n    # TODO: read the title from the command line\n    print(slugify("Hello Toolkit"))\n\n\nif __name__ == "__main__":\n    main()\n')
w("src/utils.py", 'import re\n\n\ndef slugify(text):\n    # TODO: handle unicode characters\n    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")\n\n\ndef chunk(items, size):\n    # FIXME: size=0 loops forever\n    return [items[i : i + size] for i in range(0, len(items), size)]\n')
w("src/db.py", 'import sqlite3\n\n\ndef connect(path="devnotes.db"):\n    # TODO: add connection pooling\n    return sqlite3.connect(path)\n')
w("scripts/hello.sh", '#!/usr/bin/env bash\necho "Hello from $(hostname) at $(date +%H:%M)"\n')
w("notes/todo.txt", "buy coffee\nlearn grep\nlearn sed\nlearn awk\nset up uv\nlearn docker\nlearn grep\n")
w("README.md", "# toolkit-lab\n\nPractice files for Part I of *The Practical Dev Toolkit*.\n\n- `logs/`    web server and application logs (one week)\n- `data/`    small CSV files\n- `config/`  sample configuration files\n- `src/`     a few Python files with TODO comments\n- `scripts/` a shell script to make executable\n- `notes/`   a plain text list\n")
print("created", dest)
