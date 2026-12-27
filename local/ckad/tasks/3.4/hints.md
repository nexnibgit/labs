# Hints for task 3.4

1. `kubectl set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi -n secure`
2. `kubectl explain deploy.spec.template.spec.containers.resources` if you prefer YAML.

Still stuck? `./lab.sh solution 3.4` shows the full answer.
