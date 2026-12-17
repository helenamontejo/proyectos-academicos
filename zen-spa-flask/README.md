# Zen Spa

Flask web application to manage the massages of a spa and its users, with a documented REST API. Web technologies coursework, built in five stages in March 2026. Some code identifiers, routes and database fields are in Spanish.

## Features
- CRUD of massages (name, duration, price, whether it is individual and an optional image) with data validation.
- CRUD of users.
- Sign up, log in and log out. Passwords are stored hashed.
- Two roles: each user sees and manages their own massages, and the administrator sees all of them.
- Search filters for massages by name and price range (see `docs/routes.md`).
- REST API at `/api/v1/masajes` (GET, POST, PUT and DELETE) with data validation through Pydantic and Swagger documentation at `/apidocs/`.
- Each massage requested through the API is enriched with data from an external API (`dummyjson.com`), asynchronously and with a 10-minute cache.
- API test client in `client/client.py`.

## Technologies
Flask, Jinja2, SQLAlchemy and Flask-Migrate (Alembic) with MySQL 8.0, Pydantic, Flasgger (Swagger/OpenAPI), `httpx` and `aiocache`. Dependencies are listed in `requirements.txt`.

## How to run
1. Create a virtual environment and install the dependencies:

       python -m venv venv
       source venv/bin/activate        # on Windows: venv\Scripts\activate
       pip install -r requirements.txt

2. Set the connection to your MySQL and a secret key (see `.env.example`):

       export DATABASE_URL="mysql+mysqlconnector://USER:PASSWORD@localhost/zen_spa"
       export SECRET_KEY="your-own-key"

   The application creates the `zen_spa` database if it does not exist.
3. From this folder, load the sample data (it drops and recreates the tables) and start the app:

       python -m app.seed
       flask --app app run

   It can also be started with `python -m app.app`. The website is at http://127.0.0.1:5000 and the API documentation at http://127.0.0.1:5000/apidocs/.

The Alembic migration that creates the tables is in `app/migrations/`. As an alternative to `python -m app.seed`, it can be applied with `flask --app app db upgrade -d app/migrations`.

The sample users are for development only: `admin` / `admin123`, `marta` / `marta123` and `pablo` / `pablo123`.

## How the project evolved
1. **Stage 1:** static pages in HTML and CSS (Flexbox, Grid, forms and semantic tags).
2. **Stage 2:** CRUD of massages and users with in-memory data, search filters and documentation of the RESTful routes. To generate ids I looked for the largest one and added 1, because using the size of the list produced repeated ids.
3. **Stage 3:** image upload, validation with error messages, own CSS styles and fonts.
4. **Stage 4:** data moves to a MySQL database with migrations, and sign up, log in, roles and hashed passwords are added.
5. **Stage 5 (this version):** REST API with validation, Swagger documentation, asynchronous calls to an external API with cache, logging and a test client.

## Images
Only `logo.png` is included, which is my own. The photos of the website (home page, "about us" and header background) are not included. To see them, add your images to `app/public/images/` with these names: `spa-header1.jpg`, `spa1.jpg`, `spa2.jpg`, `spa3.jpg`, `masaje1.jpg`, `masaje2.jpg`, `masaje3.jpg` and `relajacion1.jpg`.

## Author
Helena Montejo.
