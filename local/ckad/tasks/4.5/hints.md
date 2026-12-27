# Hints for task 4.5

1. Empty `podSelector: {}` = every Pod in the namespace.
2. Deny all: list both `Ingress` and `Egress` in `policyTypes` and give no `ingress:` or `egress:` rules.
3. allow-dns: `policyTypes: [Egress]`, `egress: - ports: [{protocol: UDP, port: 53}, {protocol: TCP, port: 53}]`.

Still stuck? `./lab.sh solution 4.5` shows the full answer.
