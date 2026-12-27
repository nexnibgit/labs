# Task 5.5: Report: custom columns, filtered and sorted

**The apartment picture.** This is the **resident list** you pin on the board: just names and paint colours (images), only for the back-office flats, in alphabetical order.

**Goal time: 6 minutes.**

## Task

Namespace: `observe`

Write a list of all Pods in namespace `observe` that have the label `tier=backend` into `~/ckad-lab-out/5.5-backend.txt`, with exactly two columns named `NAME` and `IMAGE` (the first container's image), sorted by Pod name.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 5.5
```{{exec}}

<details><summary>Hints</summary>

1. `-l tier=backend` filters by label.
2. `-o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image`
3. `--sort-by=.metadata.name`

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** One line.

```plain
kubectl -n observe get pods -l tier=backend --sort-by=.metadata.name \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image > ~/ckad-lab-out/5.5-backend.txt
cat ~/ckad-lab-out/5.5-backend.txt
```{{exec}}

</details>
