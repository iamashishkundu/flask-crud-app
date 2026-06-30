<div align="center">

# User Management — Flask + SQLite

CRUD app with debounced search, AJAX partial updates, and server-side validation.

</div>

---

## Stack

`Flask` · `SQLite3` · `Jinja2` · `Vanilla JS`

## Structure

```
app.py                   routes, db functions, validation
templates/
  index.html              add form, search bar, user list
  _user_list.html          list partial (shared by page load + AJAX)
  update_user.html         edit form
```

## Run

**1. Clone the repo**
```bash
git clone https://github.com/iamashishkundu/flask-crud-app.git
cd flask-crud-app
```

**2. Install dependency**
```bash
pip install flask
```
> If `pip` is not recognized, try `python -m pip install flask`

**3. Start the server**
```bash
python app.py
```

**4. Open in browser**
```
http://localhost:5000
```

> DB file and `users` table are created automatically on first run — no setup needed.

## Routes

| Route | Method | Does |
|---|---|---|
| `/` | GET | List + search users |
| `/add_user` | POST | Create |
| `/update_user/<id>` | GET/POST | Edit form / save |
| `/delete_user/<id>` | GET | Delete |
| `/search_users` | GET | Returns list fragment only (AJAX) |

## Notable

**Search** — 700ms debounce, `fetch()` swaps only the `<ul>`. No full reload → input never loses focus while typing. URL synced via `history.replaceState`.

**Validation** — single `validate_user_input()` shared by add/update. Rejects empty/oversized names, non-numeric or unrealistic ages. Returns inline errors instead of crashing.

**Queries** — parameterized (`?` placeholders) throughout, no string-built SQL.

**DB path** — `os.path.join(os.path.dirname(__file__), "example.db")` — anchors to the script's location, not the terminal's cwd.

## Not done yet

- Name field accepts digits-only input (no alpha check)
- No duplicate-name guard
- DB functions repeat connect/cursor/close — candidate for an ORM or context manager
