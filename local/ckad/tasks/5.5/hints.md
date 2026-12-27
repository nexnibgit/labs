# Hints for task 5.5

1. `-l tier=backend` filters by label.
2. `-o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image`
3. `--sort-by=.metadata.name`

Still stuck? `./lab.sh solution 5.5` shows the full answer.
