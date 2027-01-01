# Operations runbooks
## Incident triage
1. Establish impact, affected segments, timestamps and recent changes; open incident record.
2. Check interface errors, optics, link state, LACP and STP changes; compare both ends.
3. Check ARP/MAC learning, VLAN membership, trunk allowance and routing adjacency.
4. Verify DNS, DHCP, gateway reachability and application path from approved probes.
5. Escalate to firewall, carrier or application teams with sanitized evidence; avoid speculative changes.
## Controlled change
Record scope, owner, peer review, expected impact, rollback commands and maintenance window. Capture private pre-change evidence. Validate intent, confirm console access and apply one device at a time. Verify adjacency, reachability and service checks. Stop on first unexpected result; use approved rollback and recheck. Example VLAN playbooks are lab-only and do not implement automatic rollback or persistent save.
## Casino and resort boundaries
Separate payment, gaming, surveillance, voice, guest, events and management. VLANs alone are not security boundaries: enforce policy at routed firewalls or equivalent controls. Validate segmentation from authorized test points, retain evidence securely and coordinate gaming changes with compliance and operations. PCI DSS and Nevada gaming requirements require organization-specific assessment; this repository does not certify compliance.
## Interview exercises
Explain an STP topology change, LACP mismatch, BGP route leak, DHCP exhaustion, roaming complaint, VPN tunnel failure and overlapping VPC CIDR. For each, describe evidence, blast radius, safe mitigation and verification. Never claim a simulated exercise was production work.
