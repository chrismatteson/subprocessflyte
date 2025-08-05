use std::thread::sleep;
use std::time::Duration;

fn main() {
    println!("Hello, World from Rust!");
    sleep(Duration::from_secs(10));
    println!("This is being executed by Flyte subprocess!");
} 