import subprocess

api_key = "hardcoded-api-key"


def run_generated(command):
    return subprocess.run(command, shell=True)
