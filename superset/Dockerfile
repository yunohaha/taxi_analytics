FROM apache/superset:6.0.0

USER root
RUN uv pip install --python /app/.venv/bin/python \
    "clickhouse-connect>=0.8,<2" \
    psycopg2-binary \
    redis

COPY superset_config.py /app/taxi/superset_config.py

USER superset