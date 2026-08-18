FROM python:3.9-slim

WORKDIR /

RUN pip install --no-cache-dir rpyc==6.0.2

# Build context is the InterCode repository root.
COPY docker/utils/python_server.py /python_server.py

EXPOSE 3006

CMD ["python", "/python_server.py"]
