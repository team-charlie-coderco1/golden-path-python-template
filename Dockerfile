FROM python:3.12-slim AS builder

WORKDIR /src

COPY app.py test_app.py ./

RUN python -B -m unittest -v

FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY --from=builder /src/app.py ./app.py

USER 65532:65532

EXPOSE 8080

ENTRYPOINT ["python", "app.py"]
