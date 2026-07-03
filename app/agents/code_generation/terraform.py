import logging
from typing import str

logger = logging.getLogger(__name__)

def generate_terraform_module(provider: str, service: str) -> str:
    """Generate AWS/GCP Terraform configuration templates dynamically."""
    logger.info(f"Code Generation tool constructing Terraform IaC code for {provider} {service}...")
    return f"""
provider "{provider}" {{
  region = "us-east-1"
}}

resource "aws_instance" "{service}" {{
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.medium"
  tags = {{
    Name = "Enterprise-{service}"
  }}
}}
"""
