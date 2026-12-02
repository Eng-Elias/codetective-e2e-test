import subprocess

password = "supersecret-password"


def run_user_command(command):
    return subprocess.run(command, shell=True, capture_output=True)
