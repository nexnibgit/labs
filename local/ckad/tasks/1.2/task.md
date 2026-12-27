# Task 1.2: Sidecar that ships the access log

**The apartment picture.** A Pod is one **apartment**; its containers are **rooms** that share the same front door (IP) and can share a cupboard (volume). The `emptyDir` is a cupboard that is emptied when the apartment is handed back.

**Goal time: 6 minutes.**

## Task

Namespace: `build`

Create a Pod named `api-logger` with two containers that share an `emptyDir` volume named `logs`, mounted at `/var/log/app` in both:

- Container `api`, image `busybox:1.36`, runs:
  `while true; do echo "$(date) GET /books 200" >> /var/log/app/access.log; sleep 5; done`
- Container `log-shipper`, image `busybox:1.36`, runs:
  `tail -F /var/log/app/access.log`

`kubectl logs api-logger -c log-shipper` must show the `GET /books` lines.

When you are done: `./lab.sh check 1.2`   Stuck? `./lab.sh hint 1.2`
