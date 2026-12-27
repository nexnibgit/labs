# Hints for task 1.1

1. Two lines are enough for the Dockerfile: `FROM ...` and `COPY ...`.
2. `docker build -t NAME:TAG .` builds from the Dockerfile in the current folder. The real exam may give you `podman` instead: the flags are the same.
3. `docker save -o FILE IMAGE` writes the tar. `kind load docker-image IMAGE --name <cluster>` copies it into the kind nodes (kind can't pull images that only exist on your computer).
4. `kubectl run` has `--labels` and `--image-pull-policy` flags.
5. If the Pod shows `ErrImagePull`, the image was not loaded into kind, or the pull policy is `Always`.

Still stuck? `./lab.sh solution 1.1` shows the full answer.
