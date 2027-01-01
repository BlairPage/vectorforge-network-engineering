"""Read-only AWS inventory; uses the standard boto3 credential chain."""
import argparse,json
import boto3

def collect(region):
    ec2=boto3.client('ec2',region_name=region)
    result={}
    for operation,key in [('describe_vpcs','Vpcs'),('describe_subnets','Subnets'),('describe_route_tables','RouteTables'),('describe_security_groups','SecurityGroups'),('describe_vpn_connections','VpnConnections'),('describe_transit_gateways','TransitGateways')]:
        pages=ec2.get_paginator(operation).paginate() if ec2.can_paginate(operation) else [getattr(ec2,operation)()]
        result[key]=[item for page in pages for item in page.get(key,[])]
    # Emit counts only; VPN responses can contain sensitive configuration.
    return {k:len(v) for k,v in result.items()}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--region',required=True); a=p.parse_args(); print(json.dumps(collect(a.region),indent=2))
