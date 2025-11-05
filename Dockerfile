# For more information, please refer to https://aka.ms/vscode-docker-python
FROM python:3-slim

WORKDIR /app
COPY . /app

RUN python3 -m pip install termcolor pyfiglet requests


# During debugging, this entry point will be overridden. For more information, please refer to https://aka.ms/vscode-docker-python-debug
CMD ["python3", "dad_joke.py"]
