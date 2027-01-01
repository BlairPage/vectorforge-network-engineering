"""Offline intent validation; not a firewall enforcement engine."""
import ipaddress, json, sys
from pathlib import Path

def validate(p):
    errors=[]
    segments=p['segments']; names=[s['name'] for s in segments]; vlans=[s['vlan'] for s in segments]
    if len(set(names))!=len(names): errors.append('Duplicate segment')
    if len(set(vlans))!=len(vlans) or any(not 1<=v<=4094 for v in vlans): errors.append('Invalid VLAN allocation')
    nets=[ipaddress.ip_network(s['cidr']) for s in segments]+[ipaddress.ip_network(c) for c in p['cloud_cidrs']]
    for i,a in enumerate(nets):
        for b in nets[i+1:]:
            if a.overlaps(b): errors.append(f'Overlapping networks: {a} / {b}')
    for f in p['allowed_flows']:
        if f['source'] not in names or f['destination'] not in names: errors.append('Unknown flow endpoint')
        if f['protocol'] not in ('tcp','udp') or not 1<=f['port']<=65535: errors.append('Invalid transport')
        if f['source'] in ('guest','events') and f['destination'] in ('gaming','pos','management','surveillance'): errors.append('Untrusted to restricted flow')
    return errors

def permitted(p,source,destination,protocol,port):
    return any(f==dict(source=source,destination=destination,protocol=protocol,port=port) for f in p['allowed_flows'])

if __name__=='__main__':
    p=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'intent/policy.json').read_text()); errors=validate(p)
    print(json.dumps({'valid':not errors,'errors':errors,'segments':len(p['segments'])},indent=2)); sys.exit(bool(errors))
