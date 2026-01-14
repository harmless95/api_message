FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR app_chat/

RUN pip install --upgrade pip wheel "poetry==2.2.1"

RUN poetry config virtualenvs.create false

COPY my_project/pyproject.toml my_project/poetry.lock ./

RUN poetry install

COPY my_project .

CMD ["python", "main.py"]