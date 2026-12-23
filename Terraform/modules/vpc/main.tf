resource "aws_vpc" "mainvpc" {
  cidr_block = var.vpc_cidr_block
  enable_dns_support   = true
  enable_dns_hostnames = true
  tags = {
    Name = var.vpc_name
  }
}

resource "aws_subnet" "subnet" {
    vpc_id = aws_vpc.mainvpc.id
    cidr_block = var.subnet_cidr_block
    availability_zone = var.subnet_zone
    map_public_ip_on_launch = true
    tags = {
      Name = var.subnet_name
    }
}

resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.mainvpc.id
}

resource "aws_route_table" "public_rt" {
  vpc_id = aws_vpc.mainvpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }
}

resource "aws_route_table_association" "public_rt_assoc" {
  subnet_id      = aws_subnet.subnet.id
  route_table_id = aws_route_table.public_rt.id
}

resource "aws_security_group" "allow_ports" {
  vpc_id = aws_vpc.mainvpc.id

  ingress {
    description = "SSH"
    from_port = 22
    to_port = 22
    protocol = "tcp"
    cidr_blocks = [ "0.0.0.0/0" ] 
  }

  ingress {
    description = "HTTP"
    from_port = 80
    to_port = 80
    protocol = "tcp"
    cidr_blocks = [ "0.0.0.0/0" ]
  }

  ingress {
    description = "HTTPS"
    from_port = 443
    to_port = 443
    protocol = "tcp"
    cidr_blocks = [ "0.0.0.0/0" ]
  }

  # ingress {
  #   description = "App Port 8081"
  #   from_port   = 8081
  #   to_port     = 8081
  #   protocol    = "tcp"
  #   cidr_blocks = ["0.0.0.0/0"]
  # }

  # ingress {
  #   description = "App Port 8082"
  #   from_port   = 8082
  #   to_port     = 8082
  #   protocol    = "tcp"
  #   cidr_blocks = ["0.0.0.0/0"]
  # }

  # ingress {
  #   description = "App Port 8083"
  #   from_port   = 8083
  #   to_port     = 8083
  #   protocol    = "tcp"
  #   cidr_blocks = ["0.0.0.0/0"]
  # }

  ingress {
  description = "Allow Nginx to access Docker applications"

  from_port = 3001
  to_port   = 3003
  protocol  = "tcp"

  cidr_blocks = ["0.0.0.0/0"]

  # cidr_blocks = ["10.0.0.59/32"]
}


  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
