# Fictional resort architecture

| Zone | Example VLAN | Policy intent |
|---|---:|---|
| Guest | 310 | Internet only, client isolation |
| POS | 320 | Approved payment endpoints only |
| Gaming | 330 | Restricted authorized services |
| Surveillance | 340 | Restricted recorder access |
| Voice | 350 | Call control and QoS |
| Management | 360 | Bastion and AAA only |

Use redundant cores, diverse uplinks, separate VRFs where appropriate, default-deny inter-zone policy, centralized AAA, NTP, syslog and monitoring. These are design examples, not compliance certification. Validate with authorized security and gaming compliance teams.
