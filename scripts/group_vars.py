import json
import os
import subprocess
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent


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
        vars_file.write(f"    host_port: {8080 + i}\n")
        vars_file.write("\n")

    # vars_file.write(f"container_port: {3000}\n")

print("Group variables generated successfully")