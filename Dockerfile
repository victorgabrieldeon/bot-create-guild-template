
FROM python:3.12-slim

WORKDIR /app
COPY . /app

RUN pip install pdm
RUN pdm install

CMD ["pdm", "start"]