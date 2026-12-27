# Task 3.4: Requests and limits for the cache

This folder is one step of the Killercoda lab. Below is the page the learner sees.

## Files in this folder

| File | What it does |
|---|---|
| `background.sh` | Runs when the learner reaches this step: builds the starting state. |
| `foreground.sh` | Runs in the learner's terminal: waits until setup is done, then says Ready. |
| `text.md` | The task page shown on Killercoda (task, hints, solution). |
| `verify.sh` | Runs when the learner clicks Check. Passes only if every check is green. |

---

# Task 3.4: Requests and limits for the cache

**The apartment picture.** **Requests** are the electricity a flat is **guaranteed**; the building only places a flat on a floor with that much spare. **Limits** are the **fuse**: go over the memory limit and the fuse blows (OOMKilled); go over CPU and you are slowed down.

**Goal time: 6 minutes.**

## Task

Namespace: `secure`

The Deployment `cache` runs Redis with no resource settings. For its container `redis`, set:

- requests: cpu `100m`, memory `64Mi`
- limits: cpu `250m`, memory `128Mi`

When you are done, click **Check**. To see exactly which parts pass, run this:

```plain
ckad-check 3.4
```

<details><summary>Hints</summary>

1. `kubectl set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi -n secure`
2. `kubectl explain deploy.spec.template.spec.containers.resources` if you prefer YAML.

</details>

<details><summary>Solution (try first!)</summary>


**Step 1.** One command does it.

```plain
kubectl -n secure set resources deploy/cache -c redis --requests=cpu=100m,memory=64Mi --limits=cpu=250m,memory=128Mi
```

**Step 2.** Prove it.

```plain
kubectl -n secure get deploy cache -o jsonpath='{.spec.template.spec.containers[0].resources}'; echo
```

</details>
