import subprocess

# intentionally unsafe test fixture

def run_user_command(command):
    return subprocess.run(command, shell=True, capture_output=True)
