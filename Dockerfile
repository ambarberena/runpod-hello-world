### Ofical image
FROM python:3.10-slim

### work directory
WORKDIR /app

### Copy the requirements file
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

### Copy the code into the container
COPY handler.py .


### Run pytho, execute handler.py
CMD ["python", "-u", "handler.py"]