# ICAR 2025 Workshop

## Setup

- Source the workspace and build the image:

```sh
cd icar_2025_tutorial
. setup.bash
icar_sim build
```

- Run Isaac Sim in the Docker container:

```sh
icar_sim run --count 5 -o outputs
```

### Available run command arguments:

**Required:**
- `--count`, `-c` `<NUMBER>`: Number of captures to take
- `--output-path`, `-o` `<PATH>`: Output path for captured data

**Optional:**
- `--headless`: Run without GUI
- `--build`: Build Docker image before running
- `--keepalive`: Keep simulation running after completion
- `--cosmos`: Attach CosmosWriter for additional data output
