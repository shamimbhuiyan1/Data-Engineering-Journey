import os
import subprocess
import time


def wait_for_postgres(host, max_retries=5, delay_seconds=5):
    for attempt in range(1, max_retries + 1):
        result = subprocess.run(
            ["pg_isready", "-h", host],
            capture_output=True,
            text=True,
        )

        if result.returncode == 0:
            print(f"PostgreSQL at {host} is ready.")
            return True

        print(f"Waiting for PostgreSQL at {host}: {result.stdout.strip()}")
        if attempt < max_retries:
            time.sleep(delay_seconds)

    print(f"PostgreSQL at {host} is not ready after maximum retries.")
    return False


source_config = {
    "dbname": "source_db",
    "user": "postgres",
    "password": "postgres",
    "host": "source_postgres",
}

destination_config = {
    "dbname": "destination_db",
    "user": "postgres",
    "password": "postgres",
    "host": "destination_postgres",
}

for host in (source_config["host"], destination_config["host"]):
    if not wait_for_postgres(host):
        raise SystemExit(1)

dump_file = "data_dump.dump"
source_env = os.environ.copy()
source_env["PGPASSWORD"] = source_config["password"]
destination_env = os.environ.copy()
destination_env["PGPASSWORD"] = destination_config["password"]

dump_command = [
    "pg_dump",
    "-h", source_config["host"],
    "-U", source_config["user"],
    "-d", source_config["dbname"],
    "-F", "c",
    "-f", dump_file,
]
subprocess.run(dump_command, env=source_env, check=True)

restore_command = [
    "pg_restore",
    "-h", destination_config["host"],
    "-U", destination_config["user"],
    "-d", destination_config["dbname"],
    "--no-owner",
    "--no-privileges",
    dump_file,
]
subprocess.run(restore_command, env=destination_env, check=True)

print("Data transfer from source to destination completed successfully.")
