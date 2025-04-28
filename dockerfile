FROM python:3.12.3-alpine3.20

COPY ./requirements.txt /
WORKDIR /
RUN pip install -r requirements.txt

COPY ./ /app
WORKDIR /app

ENTRYPOINT [ "python", "-m", "source.api" ]
