# VECTORFORGE / Enterprise Network Engineering
![VECTORFORGE](assets/social-preview.png)

Anonymous, independent reference lab for multi-vendor network engineering, hybrid AWS connectivity and hospitality infrastructure. Built for reproducible technical demonstrations, not as a claim of production experience or regulatory certification.

## Start here
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python tests/validate.py
python -m unittest discover -s tests -v
python src/policy.py
```
For device labs, install collections with `ansible-galaxy collection install -r collections/requirements.yml`. Review the legacy ICX compatibility note before installing. Set inventory addresses to authorized lab equipment, configure SSH credentials outside Git and verify host keys. Run `ansible-playbook -i inventory/lab.yml playbooks/cisco_ios/show_version.yml --limit cisco_ios-lab`. Add `-e save_evidence=true` only for private evidence collection. Example addresses are intentionally non-routable documentation addresses. Lab changes require `-e lab_only=true -e change_approved=true -e change_ticket=LAB-001` and explicit device scope; review commands and rollback first.

## Repository map
| Path | Purpose |
|---|---|
| playbooks/ | Multi-vendor operational checks, controlled VLAN examples, Linux and AWS |
| intent/ | Fictional segmentation and approved-flow model |
| src/ | Offline policy validation and AWS read-only inventory |
| terraform/ | Isolated multi-AZ AWS VPC reference lab |
| tests/ | YAML structure and policy regression tests |
| docs/ | Architecture, security, compatibility, hybrid connectivity and runbooks |
| index.html | Responsive GitHub Pages engineering showcase |

## AWS lab
Install `pip install -r requirements-cloud.txt`. Authenticate using an authorized AWS profile or role. Run `python src/aws_audit.py --region us-west-2` or the AWS Ansible playbook with `-e aws_region=us-west-2`. Terraform instructions are in [terraform/README.md](terraform/README.md). No AWS resources are created by the audit. Terraform apply is optional and may incur charges.

## Engineering reading path
[Architecture](docs/architecture.md) · [Hybrid cloud](docs/hybrid-cloud.md) · [Runbooks](docs/runbooks.md) · [Platform compatibility](docs/platform-matrix.md) · [Security](docs/security.md)

## GitHub Pages
Upload the contents to a new repository. In Settings → Pages select Deploy from a branch, main, / (root). The site works without external JavaScript or fonts. For reliable social previews, replace the relative `og:image` and `twitter:image` paths with the absolute published Pages URL after deployment; no account URL is assumed.

## Verification scope
Offline structural and policy tests are reproducible. Vendor module execution, firmware compatibility, Terraform provider validation and real AWS connectivity require a configured lab. No live device or cloud validation is represented. The optional TGW is not attached or routed. This is a reference project, not a production deployment package.
