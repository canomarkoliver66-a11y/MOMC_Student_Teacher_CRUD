git add .
 git commit -m "add the magdagdag ng teacher"
git push
python  manage.py runserver




# MOMC Student & Teacher CRUD

A responsive Django CRUD application for student and teacher records.

## Features
- Dashboard with student and teacher totals
- Create, view, edit, search, and delete student records
- Create, view, edit, search, and delete teacher records
- Responsive sidebar/dashboard design

## Run locally (Windows / VS Code)

```powershell
py -m venv venv
venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The project uses SQLite by default for local testing. To use local PostgreSQL,
copy `.env.example` to `.env`, then fill in `DB_NAME`, `DB_USER`, `DB_PASSWORD`,
`DB_HOST`, and `DB_PORT`.

## Deploy to Render

1. Push this project to a GitHub repository.
2. Create a PostgreSQL database in Render.
3. Create a Render Web Service connected to the GitHub repository.
4. Use the included `render.yaml` settings (or set the same values in the dashboard).
5. Set `DATABASE_URL` to the PostgreSQL database's **Internal Database URL** when
   the web service and database are in the same Render region.
6. Render generates `SECRET_KEY`; keep `DEBUG=False`.
7. Deploy. The start command runs migrations and starts Gunicorn.

## Important security note

This project currently has no login or role-based access control. Anyone who can
reach the public website may add, edit, or delete records. Do not store real or
sensitive student/teacher information or deploy it for public use until proper
authentication and authorization are implemented.
