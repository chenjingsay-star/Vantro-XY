# VANTRO Storefront

A Django-powered demo storefront based on the supplied VANTRO design. The
interactive catalog, wishlist, cart, and demo checkout are client-side only;
there are no live payments, orders, or fulfilment. Product photos are served
locally from the Django static files directory.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Run the Django checks and tests with:

```bash
python manage.py check
python manage.py test
```

Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, and `DJANGO_ALLOWED_HOSTS` before
deploying. Collect static files with `python manage.py collectstatic` and serve
them through the deployment platform or a web server.

## Deploy on Vercel

The repository includes `vercel.json` with the Django framework preset. Vercel
detects the app through `manage.py`, discovers the WSGI/ASGI entrypoint from
`vantro_site/settings.py`, and collects the static files during deployment.
Set `DJANGO_SECRET_KEY` in the Vercel project environment variables before
deploying. Vercel deployment hostnames are added to Django's allowed hosts
automatically; add any custom domain to `DJANGO_ALLOWED_HOSTS`.
