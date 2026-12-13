# Parrot - learn English from books

This project helps you learn new words from the book you are reading. It uses the flashcard 
technique to increase memorization process. All you need is your book in text format, and
list of translated phrases. You can download book from https://www.gutenberg.org/ or 
https://archive.org/

## Environment
Create file .env based on secrets.env-template

    cp secrets.env-template .env

## Docker
Run docker compose to build and run containers for project

    docker compose up

Compose initializes PostgreSQL users and passwords only when the database volume is empty. Recreating containers or changing `.env` does not update roles stored in an existing volume. If PostgreSQL reports `Role "postgres" does not exist`, set `POSTGRES_USER` and `POSTGRES_DBNAME` in `.env` to the role and database used when that volume was first initialized. Connect over the container's local socket with `docker compose exec db psql -U 'INITIAL_POSTGRES_USER' -d 'INITIAL_POSTGRES_DB'`, then run `\password INITIAL_POSTGRES_USER` and enter the password from `.env`. Keep the app's `POSTGRES_USER` and `POSTGRES_DBNAME` set to those existing values. If the role exists but authentication fails, connect as that role and use `\password INITIAL_POSTGRES_USER` to set its password. Do not remove the `db-data` volume unless you intend to delete the database.

## Virtualenv
If you don't want to use docker, you can bild project in virtualenv
Run pipenv to install necessary packages:

    pipenv sync

Run install.py to install packages: dolch, punkt, averaged_perceptron_tagger, wordnet. But it is necessary only
when you want to run shell scripts.

    ./install-nltk-libraries.py

Create database user and database:

    CREATE USER parrot_user WITH PASSWORD 'MOJE_TAJNE_HASŁO';
    CREATE DATABASE parrot_database WITH OWNER parrot_user;

Copy alembic.example.ini to alembic.ini and configure it.
Run alembic migrations:

    alembic upgrade head

Add author and title to database. You can import it from prepared file data/book_list.csv 
separated by tabs (see book_list.example.csv):

    ./import_books.py

You can download book in txt format 
https://archive.org/stream/TheOldManAndTheSea-Eng-Ernest/oldmansea_djvu.txt
and load to database:

    ./load_book_content.py Ernest_Hemingway/The_Old_man_and_the_Sea.txt

The best way to prepare sentences list is using google translator and "saved":
* translate using https://translate.google.com/?sl=en&tl=pl&op=translate
* save translations
* export translations to docs.google.com
* import as csv separated by `;`
* load to db using script

Load your translations to database:

    ./load_translations.py translations/Ernest_Hemingway/The_Old_man_and_the_Sea.csv

Run FastAPI service:

    python -m uvicorn api.server:app --reload

When using Docker Compose, the app and TranslateGemma model server start together. The first start downloads the model, which is served on `127.0.0.1:8081`. Translate a phrase with:

    curl http://localhost:8000/api/v2/translation/translate -H 'Content-Type: application/json' -d '{"source_language":"English","destination_language":"Polish","phrase":"He reluctantly agreed to accompany her."}'

The response is a JSON object with a `translation` field. The model server must expose
the OpenAI-compatible `/v1/chat/completions` endpoint.

Run client based on Vue.js:

    cd client
    npm run serve

In the browser run:

    http://localhost:8080
