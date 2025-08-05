# Flyte Rust Hello World Workflow

## Build Rust Binary
```bash
cargo build --release
docker run --rm -v $(pwd):/app -w /app --platform linux/amd64 rust:1.75-slim bash -c "cargo build --release --target-dir target/linux"
```

## Run Locally with Union
```bash
union run workflow.py rust_hello_world_workflow
```

## Run Remotely with Union
```bash
union run --remote workflow.py rust_hello_world_workflow
``` 