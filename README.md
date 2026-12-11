# root-image

A Dockerfile that never sets USER, or a compose file that publishes `0.0.0.0` or mounts the docker socket. root-image prints the line.

```
python root-image.py Dockerfile compose.yml
```

```
no USER: Dockerfile
compose.yml:4 - 0.0.0.0:80:80
```

Exit code is 1 when it prints a line. The Dockerfile check is whether any line starts with `USER `. A later line that undoes it is not detected.

```
python test_root-image.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a `USER` that is later undone, and compose `network_mode: host`.
