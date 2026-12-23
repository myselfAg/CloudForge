import json
import os
import subprocess
from pathlib import Path
import argparse

project_dir = Path(__file__).resolve().parent.parent

parser = argparse.ArgumentParser()

parser.add_argument(
    "--container-port",
    type=int,
    default=int(os.environ.get("CONTAINER_PORT", "3000")),
    help="Docker container internal port"
)

args = parser.parse_args()

container_port = args.container_port

if not 1 <= container_port <= 65535:
    parser.error("Container port must be between 1 and 65535")


os.chdir(project_dir / "Terraform/environments/prod")


output = subprocess.check_output(
    ["terraform", "output", "-json", "instances"]
)


data = json.loads(output)


os.chdir(project_dir)


app_server_ip = None


for instance in data:
    if "web_server-2" in instance["hostname"].lower():
        app_server_ip = instance["private_ip"]
        break


if app_server_ip is None:
    raise Exception("App server not found in Terraform output")


with open("Ansible/inventory/group_vars/all.yml", "w") as vars_file:

    vars_file.write(f"app_server_ip: {app_server_ip}\n")
    vars_file.write('server_name: "_"\n')
    vars_file.write("docker_image: nginx\n")

    vars_file.write("\ncontainers:\n")

    for i in range(1, 4):
        vars_file.write(f"  - name: app{i}\n")
        vars_file.write(f"    host_port: {int(container_port) + i}\n")
        vars_file.write("\n")

    vars_file.write(f"container_port: {container_port}\n")

print("Group variables generated successfully")