ami_id = "ami-01a00762f46d584a1"
instance_count = 2
instance_type = "t2.micro"
instance_name = "web_server"

vpc_cidr_block = "10.0.0.0/16"
vpc_name = "myvpc"

subnet_cidr_block = "10.0.0.0/24"
subnet_name = "subnet1"
subnet_zone = "ap-south-1b"

from_port = 3001
to_port = 3003