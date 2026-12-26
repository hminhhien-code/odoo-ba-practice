# Python 3.13, the version the local Odoo runs on.
FROM mcr.microsoft.com/devcontainers/python:1-3.13-bookworm

# Build dependencies of Odoo's requirements.txt (python-ldap, psycopg2, lxml, Pillow),
# the PostgreSQL 19 client (pg_restore must match the pg_dump that made the backups),
# and wkhtmltopdf 0.12.6.1 with patched Qt, which Odoo needs for PDF reports.
# The base image ships a Yarn apt source whose signing key has expired, which makes
# apt-get update fail; Odoo does not need Yarn, so drop it.
RUN rm -f /etc/apt/sources.list.d/yarn.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates curl gnupg \
        libldap2-dev libsasl2-dev libpq-dev libxml2-dev libxslt1-dev \
        libjpeg-dev zlib1g-dev libffi-dev \
    && install -d /usr/share/postgresql-common/pgdg \
    && curl -fsSL https://www.postgresql.org/media/keys/ACCC4CF8.asc \
        -o /usr/share/postgresql-common/pgdg/apt.postgresql.org.asc \
    && echo "deb [signed-by=/usr/share/postgresql-common/pgdg/apt.postgresql.org.asc] https://apt.postgresql.org/pub/repos/apt bookworm-pgdg main 19" \
        > /etc/apt/sources.list.d/pgdg.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends postgresql-client-19 \
    && curl -fsSL -o /tmp/wkhtmltox.deb \
        https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6.1-3/wkhtmltox_0.12.6.1-3.bookworm_amd64.deb \
    && apt-get install -y --no-install-recommends /tmp/wkhtmltox.deb \
    && rm /tmp/wkhtmltox.deb \
    && rm -rf /var/lib/apt/lists/*
