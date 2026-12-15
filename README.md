# Games That Teach

New media final project website: how video games can help 5th–8th graders with math. Django, 5 pages, no database.

## Run locally

```bash
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt

export DJANGO_DEBUG=True    # Windows PowerShell: $env:DJANGO_DEBUG="True"
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.

## Run with Docker

```bash
cp .env.example .env        # then put a real secret key in .env
docker compose up --build
```

Then open `http://localhost:8080/`.

## Deploy to AWS Lightsail

Same as PokéCalc: push the image to a Lightsail container service, open port 8000, and set the health check path to `/health/`. Environment variables:

- `DJANGO_SECRET_KEY`: any long random string
- `DJANGO_ALLOWED_HOSTS`: the Lightsail domain, like `games-that-teach.xxxxx.us-east-2.cs.amazonlightsail.com`

## Adding the video

Upload it to YouTube, then paste the video ID into `YOUTUBE_ID` in `pages/urls.py`.
