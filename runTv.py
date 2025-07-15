from ssh_manager import SSHManager

if __name__ == '__main__':
    host = "192.168.0.7"
    username = "root"
    password = "your_password"  # Add your password if needed
    ssh_manager = SSHManager(host, username, password)

    commands = [
        "ls -l",
        "pwd",
        "whoami"
    ]

    try:
        ssh_manager.start_ssh_connection()
        for command in commands:
            result = ssh_manager.execute_command(command)
            print(f"Command: {command}")
            print("Output:", result["output"])
            print("Error:", result["error"])
    finally:
        ssh_manager.stop_ssh_connection()