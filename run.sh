#!/usr/bin/env sh

set -eu

if [ -x ".venv/bin/alembic" ]; then
    ALEMBIC=".venv/bin/alembic"
else
    ALEMBIC="alembic"
fi

if [ -x ".venv/bin/uvicorn" ]; then
    UVICORN=".venv/bin/uvicorn"
else
    UVICORN="uvicorn"
fi

"$ALEMBIC" upgrade head
exec "$UVICORN" app.main:app --reload