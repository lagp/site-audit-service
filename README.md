# site-audit-service

A web performance audit service: it runs [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about)
on a URL, stores every result and compares measurements over time.

> **Status: in development.** Only the project skeleton exists so far: the API answers
> `GET /health`. Audits, history and comparisons are on their way.

## Run it with Docker Compose

Requirements: Docker with the Compose plugin.

```bash
cp .env.example .env        # then edit the values; .env is never committed
docker compose up --build
```

The API listens on <http://localhost:8000>:

```bash
curl http://localhost:8000/health   # {"status":"ok"}
```

Interactive API docs are at <http://localhost:8000/docs>.

## License

[MIT](LICENSE)
