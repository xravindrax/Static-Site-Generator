# Static Site Generator

A web application built with **Django** that lets users create a static website by writing page content in **Markdown**, preview it as HTML, and download the selected pages as a ZIP file of `.html` files.

This project was built during a **Django Web Development Internship in Lucknow**.

## Overview

Static Site Generator is a simple content-to-website tool:

1. Sign up / log in.
2. Create a website (title + summary).
3. Add pages to it — each page is a filename (e.g. `index.md`) plus Markdown text.
4. Preview any page to see its Markdown rendered as HTML.
5. Select pages and download them as a ZIP of generated HTML files.

## Features

- **User authentication** — sign up, log in, and log out (`authentication` app, using Django's built-in `User` model)
- **Create & manage websites** — each user creates sites with a title and summary, and can delete them
- **Markdown pages** — add, edit, delete, and preview pages belonging to a website
- **Live preview** — Markdown is converted to HTML with Python-Markdown
- **Download as static site** — selected pages are converted to `.html` files, zipped (via `zipfile`), and downloaded
- **Responsive UI** — Bootstrap 5 forms (django-crispy-forms + crispy-bootstrap5) on the "Massively" HTML5 UP theme

## Tech Stack

| Layer                | Technology                                                                 |
| -------------------- | -------------------------------------------------------------------------- |
| Backend              | Python, Django 3.2.13                                                      |
| Database             | SQLite (default Django development database)                               |
| Markdown → HTML      | Python-Markdown (`web/utils.py`)                                           |
| Forms UI             | django-crispy-forms with the Bootstrap 5 template pack                      |
| Frontend             | HTML/CSS/JavaScript, Bootstrap 5, jQuery, Font Awesome                     |
| Theme                | "Massively" by HTML5 UP (free for personal and commercial use, see `templates/layout/base.html`) |

## How It Works

- `Website` and `Page` models (`web/models.py`) store sites and their Markdown pages in the database. Each page belongs to one website and each website belongs to one user.
- `generate_html_from_md()` in `web/utils.py` converts Markdown text to HTML using `markdown.markdown()`.
- On download, `create_html_file()` writes the converted HTML into the `tmp/` folder and `create_zip()` bundles the selected files into a ZIP that is returned as a file download.

## Project Structure

```
Static-Site-Generator/
├── manage.py
├── requirements.txt
├── staticsite/            # Project settings, root URLs, WSGI/ASGI
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── web/                   # Main app: websites, pages, preview, download
│   ├── models.py          # Website, Page
│   ├── views.py
│   ├── forms.py           # WebsiteForm, PageForm
│   ├── utils.py           # Markdown → HTML, file + ZIP creation
│   ├── urls.py
│   └── migrations/
├── authentication/        # Sign up / login / logout
│   ├── forms.py           # LoginForm, SignUpForm
│   ├── views.py
│   └── urls.py
├── templates/
│   ├── layout/            # base.html, dashboard.html
│   ├── includes/          # navigation, footer, notifications
│   ├── accounts/          # login.html, signup.html
│   ├── index.html  about.html  generic.html
│   ├── mysites.html  site_detail.html  site_download.html
│   └── page_edit.html  page_preview.html
├── assets/                # Source static files (STATICFILES_DIRS)
├── static/                # Collected static files (STATIC_ROOT)
└── tmp/                   # Generated .html files and ZIP during download
```

## Data Model

| Model     | Fields                                                            |
| --------- | ----------------------------------------------------------------- |
| `Website` | `title` (unique), `summary`, `created_on`, `user` (FK → User), `is_generated` |
| `Page`    | `text` (Markdown content), `filename` (unique, e.g. `index.md`), `website` (FK → Website) |

## URL Routes

| Route                            | Description                                  |
| -------------------------------- | -------------------------------------------- |
| `/`                              | Home page — lists all websites               |
| `/about/`, `/generic/`           | Static information pages                     |
| `/signup/`                       | Create a new account                         |
| `/signin/`                       | Log in                                       |
| `/logout/`                       | Log out                                      |
| `/sites/user/`                   | My sites — create a new website              |
| `/sites/user/<id>/`              | Website detail — add/manage its pages        |
| `/sites/download/<id>/`          | Select pages and download them as a ZIP      |
| `/sites/user/<id>/delete/`       | Delete a website                             |
| `/page/edit/<id>/`               | Edit a page                                  |
| `/page/delete/<id>/`             | Delete a page                                |
| `/page/preview/<id>/`            | Preview a page's rendered HTML               |
| `/admin/`                        | Django admin                                 |

## Getting Started

### Prerequisites

- Python 3.8–3.10 (recommended — this project uses Django 3.2.13)
- pip

### Installation

```bash
git clone https://github.com/xravindrax/Static-Site-Generator.git
cd Static-Site-Generator

# Create and activate a virtual environment
python -m venv venv

# Windows (PowerShell)
venv\Scripts\activate

# macOS / Linux
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# (Optional) Create an admin user
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Then open <http://127.0.0.1:8000/> in your browser and sign up to start creating sites.

### Using the App

1. Go to `/signup/` and create an account, then log in at `/signin/`.
2. Open **My Sites** (`/sites/user/`) and create a website with a title and summary.
3. Open the website and add pages. A page needs a filename such as `index.md` (the `.md` extension is expected) and Markdown content, for example:

   ```markdown
   # Hello World

   This page was written in **Markdown**.
   ```

4. Use **Preview** to see the rendered HTML.
5. Open the website's **Download** page, tick the pages you want, and download the ZIP containing the generated `.html` files.

## Known Limitations

- This is an internship learning project built in 2022 on Django 3.2.13; use an older Python version (3.8–3.10) to run it as-is.
- `DEBUG = True`, the `SECRET_KEY`, and `ALLOWED_HOSTS` in `staticsite/settings.py` are development defaults — change them before any production deployment.
- Downloaded `.html` files contain the HTML converted from Markdown; they are not wrapped in a full site template.
- There are no automated tests yet (`tests.py` files are placeholders).

## Acknowledgements

- Built during a Django Web Development Internship in Lucknow.
- UI theme: "Massively" by HTML5 UP.
- Built with Django, django-crispy-forms, crispy-bootstrap5, and Python-Markdown.

## Made by:- RAVINDRA KR PRIYADARSHI
