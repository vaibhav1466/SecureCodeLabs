FROM node:22-bookworm-slim@sha256:c88745c2d38bc82ba20d2bdfdb18423b1d2b8968dbcfc6dbae140044ed14b31e AS editor
WORKDIR /build
COPY package*.json ./
RUN npm ci --ignore-scripts
COPY assets assets
RUN npm run build

FROM python:3.14-slim-bookworm@sha256:4d84f2ac464feeb211ba2fdc3e8766446938404b01ab71b16171404119d20b85
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && pip check
COPY . .
COPY --from=editor /build/static/ static/
RUN SECRET_KEY="$(python -c 'import secrets;print(secrets.token_hex(40))')" python manage.py collectstatic --noinput
USER 10001:10001
CMD ["gunicorn","config.wsgi","--bind","0.0.0.0:8000","--no-control-socket","--workers","2"]
