# base python image
FROM python:3.12-slim

# prevent python generating .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# display python output immediately
ENV PYTHONUNBUFFERED=1

# set work directory
WORKDIR /app

# install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# copy project into container
COPY . .

RUN mkdir -p database reports

ENTRYPOINT ["bash", "run_qualifications"]
