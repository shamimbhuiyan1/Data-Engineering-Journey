# This is a Dockerfile for a custom Postgres image with Python installed.primiraly for running basic elt scripts.
# FROM postgres:19
# RUN apt-get update && apt-get install -y --no-install-recommends python3 \
#     && rm -rf /var/lib/apt/lists/*
# COPY elt_script.py .
# CMD ["python3", "elt_script.py"]
    

FROM postgres:19
RUN apt-get update && apt-get install -y postgresql-client cron

COPY start.sh /app/start.sh
WORKDIR /app
#when the container starts, it will run the start.sh script, which will start the cron daemon and then start the Postgres server.
RUN echo "0 3 * * * python/app/elt_script.py |crontab  -
COPY elt_script.py .
CMD ["python3", "elt_script.py"]
    