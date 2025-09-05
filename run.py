import subprocess
import sys
import time
import os

def run():
    """
    This script launches the MCP server and all the agents as background processes,
    then starts the user simulator in the foreground.
    """
    # Create a directory for logs if it doesn't exist
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    # List of processes to start. We use the `-m` flag for packages.
    processes_to_start = [
        ["mcp_server/server.py"],
        ["-m", "agents.triage_agent"],
        ["-m", "agents.billing_agent"],
        ["-m", "agents.tech_agent"],
        ["-m", "agents.fallback_agent"],
    ]

    processes = []
    log_files = []

    print("Starting MCP server and agents...")

    for i, script_args in enumerate(processes_to_start):
        log_file_path = os.path.join(log_dir, f"{script_args[-1].split('.')[-1]}_{i}.log")
        log_file = open(log_file_path, 'w')
        log_files.append(log_file)

        # We use sys.executable to ensure we're using the same python interpreter.
        process = subprocess.Popen([sys.executable] + script_args, stdout=log_file, stderr=subprocess.STDOUT)
        processes.append(process)
        print(f"- Started {' '.join([sys.executable] + script_args)} (PID: {process.pid}), logging to {log_file_path}")

    print("\nAll background processes started. Giving them a moment to initialize...")
    time.sleep(5) # Wait for services to be ready

    print("\nStarting user simulator...")
    
    try:
        # Run the user simulator in the foreground.
        subprocess.run([sys.executable, "client/user_simulator.py"], check=True)
    except (subprocess.CalledProcessError, KeyboardInterrupt):
        print("\nUser simulator exited.")
    finally:
        print("\nTerminating background processes...")
        for process in processes:
            process.terminate()
        
        # Wait for all processes to terminate
        for process in processes:
            process.wait()

        for log_file in log_files:
            log_file.close()

        print("All processes terminated. Exiting.")

if __name__ == "__main__":
    run()
