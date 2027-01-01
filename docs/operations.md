# Operational runbook

1. Confirm authorization, maintenance window, device model, firmware and out-of-band access.
2. Collect interface, VLAN, STP, LACP and routing baselines. Store configuration backups in encrypted restricted storage; never commit them.
3. Review intended changes and rollback commands with a peer. Test on equivalent lab hardware.
4. Apply to one device at a time. Stop on unexpected results.
5. Compare post-change state, verify service reachability and redundancy; obtain application-owner signoff.
6. Roll back using approved device-specific procedures if acceptance criteria fail.

Troubleshooting: check physical errors and optics, VLAN/trunk consistency, STP state, LACP membership, ARP/MAC tables, routing adjacency, ACLs, DNS/DHCP and application health in that order as appropriate.

Wireless: review controller/AP inventory, RF utilization, roaming, authentication and guest isolation. Firewall: review zone policies, rule shadowing, logging and permitted flows. These are manual checklists, not implemented vendor integrations.
