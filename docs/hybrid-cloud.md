# Hybrid connectivity design
## Decision matrix
| Pattern | Use | Tradeoff |
|---|---|---|
| Site-to-Site VPN | Rapid encrypted connectivity | Internet variability; two tunnels |
| Direct Connect | Predictable private transport | Circuit lead time; not encrypted by default |
| Transit Gateway | Multi-VPC routing | Attachment and processing costs |
| PrivateLink | Service-specific access | Not general transitive routing |

Use distinct on-prem and cloud prefixes; reject overlaps in CI. Advertise only approved aggregates over BGP, use explicit prefix filters, maximum-prefix controls and separate routing domains. A production design should use diverse physical paths, redundant customer gateways and independent failure domains. Direct Connect encryption requires a suitable MACsec or VPN design. Use separate TGW route tables for restricted and shared-service domains; do not propagate guest routes into payment or gaming domains. Route 53 Resolver endpoints and conditional forwarding require explicit DNS policy. Enable VPC Flow Logs and CloudWatch alarms with retention and access controls. Verify MTU/MSS, asymmetric routing, tunnel status, BGP convergence and DNS resolution during an approved failover exercise. The Terraform example intentionally creates no inter-VPC forwarding. AWS audit script uses read-only EC2 Describe permissions and outputs counts only.
