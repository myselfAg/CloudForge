import json
import os
import subprocess
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

key_path = os.getenv(
    "ANSIBLE_KEY_PATH",
    os.path.expanduser("~/.ssh/cloudforge-key")
)

os.chdir(project_dir / "Terraform/environments/prod")

output = subprocess.check_output(
    ["terraform", "output", "-json", "instances"]
)

data = json.loads(output)

os.chdir(project_dir)

with open("Ansible/inventory/hosts.ini", "w") as inv:

    inv.write("[nginx_server]\n")
    for instance in data:
        if "web_server-1" in instance["hostname"].lower():
            inv.write(
                f'{instance["hostname"]} ansible_host={instance["public_ip"]}\n'
            )

    inv.write("\n[app_server]\n")
    for instance in data:
        if "web_server-2" in instance["hostname"].lower():
            inv.write(
                f'{instance["hostname"]} ansible_host={instance["public_ip"]}\n'
            )

    inv.write("\n[all:vars]\n")
    inv.write("ansible_user=ubuntu\n")
    inv.write(
        f"ansible_ssh_private_key_file={key_path}\n"
    )

print("Inventory generated successfully")