FROM python:3.13-alpine
ARG BUILD_VERSION=dev
ENV FM_VERSION=$BUILD_VERSION
WORKDIR /app
COPY server.py card.template.js ./
COPY www ./www
CMD ["python", "server.py"]
