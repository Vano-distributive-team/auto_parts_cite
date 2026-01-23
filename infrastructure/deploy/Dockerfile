FROM python:3.13-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        postgresql-client \
        gcc \
        python3-dev \
    && rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --shell /bin/bash app
RUN mkdir -p /home/app/static && chown -R app:app /home/app
USER app
WORKDIR /home/app

COPY --chown=app:app requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=app:app auto_parts_site_project/ .

ENV PATH="/home/app/.local/bin:${PATH}"

COPY --chown=app:app infrastructure/deploy/docker-entrypoint.sh .
RUN chmod +x docker-entrypoint.sh

ENTRYPOINT [ "/home/app/docker-entrypoint.sh" ]

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "auto_parts_site.wsgi:application"]
