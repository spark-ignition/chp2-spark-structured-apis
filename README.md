# chp2-spark-structured-apis
This repo contains the example code for chapter 2 of Learning Spark v3.

# Docker
This project utilizes Docker to run examples. If you have never installed Docker before, you have a few options:
1. Docker Desktop: [Mac](https://docs.docker.com/desktop/setup/install/mac-install/), [Windows](https://docs.docker.com/desktop/setup/install/windows-install/), or [Linux](https://docs.docker.com/desktop/setup/install/linux/)
2. [Colima](https://github.com/abiosoft/colima): Container Runtime for macOS and Linux

You will know that things are setup correctly and running when you can do the following from the root of this repo:

1. `docker compose up` - this will download Apache Spark 4.2 (pinned release sha256 for arm64)
2. execute `docker ps` and get back something like below (the container ID will be different for you):

| CONTAINER ID | IMAGE        | COMMAND                    | CREATED       | STATUS       | PORTS                                                                                                        | NAMES |
| ------------ | ------------ | -------------------------- | ------------- | ------------ | ------------------------------------------------------------------------------------------------------------ | ----- |
| 7b8b2f616fb2 | 26e58aa05ab7 | "/opt/entrypoint.sh …"      | 8 minutes ago | Up 6 minutes | 0.0.0.0:4040->4040/tcp, [::]:4040->4040/tcp, 0.0.0.0:8888-8889->8888-8889/tcp, [::]:8888-8889->8888-8889/tcp | spark |

3. You can `attach` to the running `spark` container by executing: `docker attach spark`. This will open up the pyspark shell and allow you to start pasting away!

## Examples
The code in the [examples directory](./examples/) can be typed by hand, pasted, or applied via your favorite agent into the `pyspark` shell.