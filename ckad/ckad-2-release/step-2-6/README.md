# Task 2.6: Helm: install, then upgrade the shelf chart

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 2.6: Helm: install, then upgrade the shelf chart

**The apartment picture.** A **Helm chart** is a **furnished-apartment package**: the floor plan plus a form (values) where you fill in the number of apartments and the paint colour. Each install or change is a numbered release.

**Goal time: 6 minutes.**

## Task

Namespace: `release`

The lab folder `/opt/ckad-lab` has a chart at `files/charts/bookstore-web`.

1. Install it as release `shelf` in namespace `release`, with `replicaCount=2` and `image.tag=1.27-alpine`.
2. Upgrade the release so it runs **3** replicas. The image tag must stay `1.27-alpine`.
3. Write the output of `helm list -n release` into `~/ckad-lab-out/2.6-releases.txt`.

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 2.6
```

<details><summary>Hints</summary>

1. `helm show values files/charts/bookstore-web` shows the form you can fill in.
2. `helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine`
3. Trap: `helm upgrade --set replicaCount=3` alone resets `image.tag` to the chart default. Add `--reuse-values`, or pass both values again.
4. `helm history shelf -n release` shows the revisions.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** Install with your two values (run from `/opt/ckad-lab`).

```plain
cd /opt/ckad-lab
helm install shelf files/charts/bookstore-web -n release --set replicaCount=2 --set image.tag=1.27-alpine
```

**Step 2.** Upgrade, keeping the earlier values.

```plain
helm upgrade shelf files/charts/bookstore-web -n release --reuse-values --set replicaCount=3
helm history shelf -n release
```

**Step 3.** Save the list.

```plain
helm list -n release > ~/ckad-lab-out/2.6-releases.txt
```

</details>
