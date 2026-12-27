# Final mock: the whole bookstore in 60 minutes

12 tasks, every stage mixed, scored out of 100. **66 passes**, like the real exam. Set a 60-minute timer and use only kubernetes.io/docs, as in the exam.

Set up: `./lab.sh mock start`. Grade: `./lab.sh mock grade`. Answers: `mock/SOLUTIONS.md` (only after grading).

Tips: skip any task that takes more than 6 minutes and come back to it. Each task says its namespace: always add `-n`.

## M1. Pod with labels  (5%, stage 1 Build)

Namespace `m-build`. Create a Pod `quick`, image `busybox:1.36`, command `sleep 3600`, with labels `app=quick` and `tier=tools`.

## M2. Init container and shared volume  (9%, stage 1 Build)

Namespace `m-build`. Create a Pod `reader` with an `emptyDir` volume `data`. An init container `seed` (`busybox:1.36`) writes `chapter-1` into `/data/book.txt`. The main container `read` (`busybox:1.36`) runs `cat /data/book.txt && sleep 3600`. Both mount `data` at `/data`.

## M3. Rolling update with a change-cause  (8%, stage 2 Release)

Namespace `m-release`. Update Deployment `novels` to image `nginx:1.27-alpine`. During the update at most **2** extra Pods may be created and **0** may be unavailable. Set the annotation `kubernetes.io/change-cause` to `mock upgrade`.

## M4. CronJob with a deadline  (8%, stage 2 Release)

Namespace `m-release`. Create a CronJob `cleanup` that runs every 10 minutes, image `busybox:1.36`, command `echo cleanup done`. Each Job must be stopped after **30** seconds, and only **1** successful Job is kept in history.

## M5. ConfigMap from a file, mounted  (8%, stage 3 Secure)

Namespace `m-secure`. Create a ConfigMap `ui-config` from the file `~/ckad-lab-out/mock/ui.properties` (the key must be `ui.properties`). Mount it into Deployment `ui` at `/etc/ui`.

## M6. ServiceAccount that can read ConfigMaps  (9%, stage 3 Secure)

Namespace `m-secure`. Create a ServiceAccount `auditor`, a Role `cm-viewer` that can `get` and `list` ConfigMaps, and a RoleBinding `auditor-cm` that gives the Role to the ServiceAccount.

## M7. Security context and resources  (8%, stage 3 Secure)

Namespace `m-secure`. Create a Pod `locked`, image `busybox:1.36`, command `sleep 3600`. It runs as user `1000` and group `3000`, privilege escalation is not allowed, and the container requests `50m` CPU / `32Mi` memory with limits `100m` / `64Mi`.

## M8. ClusterIP Service on a custom port  (8%, stage 4 Network)

Namespace `m-net`. Expose Deployment `pay` (container port `5678`) as a ClusterIP Service `pay` on port `8080`.

## M9. Ingress for the pay API  (9%, stage 4 Network)

Namespace `m-net`. Create an Ingress `store` with class `nginx`, host `shop.local`, path `/pay` of type `Prefix` going to Service `pay` port `8080`.

## M10. NetworkPolicy for the pay Pods  (9%, stage 4 Network)

Namespace `m-net`. Create a NetworkPolicy `pay-from-front` so that Pods with label `app=pay` accept incoming traffic only from Pods with label `role=frontend` (same namespace), on TCP port `5678`.

## M11. Fix: CreateContainerConfigError  (9%, stage 6 Fix)

Namespace `m-fix`. The Deployment `stock` doesn't start. Find out why and fix it **without changing the Deployment**. The app must run in mode `live`.

## M12. Liveness probe with a command  (10%, stage 5 Observe)

Namespace `m-observe`. Add a liveness probe to the container of Deployment `tracker` that runs the command `cat /tmp/healthy`, starts after `5` seconds and repeats every `5` seconds.
