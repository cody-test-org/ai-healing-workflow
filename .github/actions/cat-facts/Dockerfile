FROM python:3

# Keep app files in a dedicated dir so absolute paths are stable in the runner
WORKDIR /app

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Use an absolute path so it works even when the runner sets workdir to /github/workspace
CMD [ "python", "/app/src/main.py" ]
