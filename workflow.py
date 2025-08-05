from flytekit import workflow, task, map_task, ImageSpec
from union import ActorEnvironment
from typing import List
import subprocess
import os
import platform


# Detect platform and choose correct binary path
darwin_path = "target/release/hello_world"
linux_path = "target/linux/release/hello_world"
if platform.system() == "Darwin":  # macOS
    binary_path = "./" + darwin_path
else:  # Linux
    binary_path = "./" + linux_path


# Define the image spec for Union
image_spec = ImageSpec(
    builder="union",
    registry=os.environ.get("IMAGE_SPEC_REGISTRY"),
    copy=[darwin_path, linux_path]
)

actor = ActorEnvironment(
    name="actor",
    replica_count=2,
    ttl_seconds=30,
    container_image=image_spec,
)


@actor.task()
def execute_rust_hello_world_v4(task_id: int) -> str:
    """
    Execute the Rust hello world program using subprocess.
    This task will be mapped over multiple times.
    """
    # Execute the Rust program
    result = subprocess.run(
        [binary_path],
        capture_output=True,
        text=True,
        check=True
    )
    
    return result.stdout


@workflow
def rust_hello_world_workflow(
    num_tasks: int = 10
) -> List[str]:
    """
    Flyte workflow that executes the Rust hello world program multiple times using map task.
    
    Args:
        num_tasks: Number of times to execute the Rust hello world program
    """
    # Use map_task to execute the Rust program multiple times
    results = map_task(execute_rust_hello_world_v4)(task_id=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
    
    return results


if __name__ == "__main__":
    # For local testing
    results = rust_hello_world_workflow(num_tasks=3)
    for i, result in enumerate(results):
        print(f"Task {i} result:")
        print(result)
        print("-" * 50)