terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
variable "region" { default = "us-west-2" }
variable "enable_transit_gateway" { default = false }
provider "aws" { region = var.region }
data "aws_availability_zones" "available" { state = "available" }
resource "aws_vpc" "lab" {
  for_each = { shared = "10.80.0.0/16", application = "10.81.0.0/16" }
  cidr_block = each.value
  enable_dns_support = true
  enable_dns_hostnames = true
  tags = { Name = "vectorforge-${each.key}", Environment = "lab" }
}
locals {
  subnets = { for pair in setproduct(keys(aws_vpc.lab), ["0", "1"]) : "${pair[0]}-${pair[1]}" => { vpc = pair[0], az = tonumber(pair[1]) } }
}
resource "aws_subnet" "private" {
  for_each = local.subnets
  vpc_id = aws_vpc.lab[each.value.vpc].id
  cidr_block = cidrsubnet(aws_vpc.lab[each.value.vpc].cidr_block, 8, each.value.az)
  availability_zone = data.aws_availability_zones.available.names[each.value.az]
  map_public_ip_on_launch = false
  tags = { Name = each.key }
}
resource "aws_route_table" "isolated" {
  for_each = aws_vpc.lab
  vpc_id = each.value.id
}
resource "aws_route_table_association" "private" {
  for_each = local.subnets
  subnet_id = aws_subnet.private[each.key].id
  route_table_id = aws_route_table.isolated[each.value.vpc].id
}
resource "aws_ec2_transit_gateway" "lab" {
  count = var.enable_transit_gateway ? 1 : 0
  description = "Optional isolated lab transit hub"
  default_route_table_association = "disable"
  default_route_table_propagation = "disable"
}
output "vpc_ids" { value = { for k,v in aws_vpc.lab : k => v.id } }
