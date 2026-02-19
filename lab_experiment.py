import os
import subprocess

repo_path = "myrepo"
os.makedirs(repo_path, exist_ok=True)
os.chdir(repo_path)

subprocess.run(["git", "init"])
with open("file.txt", "w") as f:
    f.write("Hello DevOps")

subprocess.run(["git", "add", "file.txt"])
subprocess.run(["git", "commit", "-m", "Initial Commit"])

print("Repository initialized and committed successfully.")
import time
import subprocess

while True:
    status = subprocess.check_output(["git", "status"]).decode()
    print(status)
    time.sleep(10)
