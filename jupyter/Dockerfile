FROM python:3.14-slim

RUN python -m pip install --no-cache-dir jupyterlab clickhouse-connect pandas matplotlib

WORKDIR /work

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]