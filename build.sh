#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
prisma py fetch
prisma generate --schema=app/prisma/schema.prisma
