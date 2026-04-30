FROM astrocrpublic.azurecr.io/runtime:3.2-3

RUN python -m venv .venv && source .venv/bin/activate && \
    pip install --no-cache-dir dbt-bigquery && deactivate