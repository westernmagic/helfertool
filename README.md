![Helfertool](https://raw.githubusercontent.com/helfertool/graphics/main/logo/logo_with_text_green.png)

Helfertool is a Python3 and Django based tool that allows to manage the
volunteers or staff for an event. See <https://www.helfertool.org> for more information.

We have a Matrix room now to discuss development and administration of the Helfertool: [#helfertool:matrix.org](https://matrix.to/#/#helfertool:matrix.org)

[![Matrix](https://www.helfertool.org/img/matrix-badge-github.svg)](https://matrix.to/#/#helfertool:matrix.org)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=helfertool_helfertool&metric=alert_status)](https://sonarcloud.io/dashboard?id=helfertool_helfertool)

# Install

Please have a look at the
[admin guide](https://docs.helfertool.org/admin/index.html)
in our documentation.

## Fresh deployment with Docker Compose (`winterkongress`)

Run these steps from a checkout of the `winterkongress` branch with Docker Compose installed.

1. **Prepare `.env`.** Copy the [environment template](.env.example) without overwriting an existing file:

   ```sh
   (umask 077; set -C; cat .env.example > .env)
   ```

   Set the four required secrets (`HELFERTOOL_SECRET`, `HELFERTOOL_RABBITMQ_PASSWORD`,
   `HELFERTOOL_POSTGRES_ADMIN_PASSWORD`, and `HELFERTOOL_DB_PASSWORD`) to separate values
   generated with `openssl rand -hex 32`. Add:

   ```dotenv
   HELFERTOOL_IMAGE=ghcr.io/westernmagic/helfertool:winterkongress
   ```

   SMTP is optional for startup but required to send invitations, registration confirmations,
   and password reset emails. Fill in the SMTP section of `.env` to enable delivery.

2. **Provide a TLS certificate.** Put the certificate chain in `.tls/fullchain.pem` and
   the private key in `.tls/privkey.pem`. A self-signed certificate for `localhost` is
   enough for local testing. For a public deployment, set `HELFERTOOL_HOSTNAME` to your
   domain, use a trusted certificate, and expose HTTPS through the intended interface or
   reverse proxy. The default Compose setup binds to loopback only.

3. **Pull the image and start the services.**

   ```sh
   docker pull --platform linux/amd64 ghcr.io/westernmagic/helfertool:winterkongress
   docker compose up -d --wait
   ```

   If the pull is denied, sign in to GHCR with credentials that have package read access.
   Helfertool runs the database migrations on startup.

4. **Load the default settings and create an admin.**

   ```sh
   docker compose exec helfertool helfertool init
   docker compose exec helfertool helfertool manage createsuperuser
   ```

   Run `init` only for a fresh database. Then sign in at <https://localhost/login/>
   or at the hostname you configured.

# Environment for development

Please have a look at the
[development guide](https://docs.helfertool.org/development/environment.html)
in our documentation.

# Issues

Please feel free to create issues here in Github!

# License

Copyright (C) 2015-2026  Sven Hertle and contributors

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as
published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
