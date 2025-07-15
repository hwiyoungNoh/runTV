import paramiko
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class SSHManager:
    def __init__(self, host, username, password=None):
        self.host = host
        self.username = username
        self.password = password
        self.client = None

    def start_ssh_connection(self):
        if self.client is not None:
            logging.info("SSH connection is already established")
            return

        logging.info("Attempting SSH connection...")

        self.client = paramiko.SSHClient()
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            self.client.connect(self.host, username=self.username, password=self.password)
            logging.info("SSH connection established")
        except Exception as e:
            logging.error(f"Error establishing SSH connection: {e}")
            self.client = None
            raise

    def execute_command(self, command):
        if self.client is None:
            raise Exception("SSH connection is not established")

        try:
            logging.info(f"Executing command: {command}")
            stdin, stdout, stderr = self.client.exec_command(command)
            stdout_str = stdout.read().decode()
            stderr_str = stderr.read().decode()
            logging.info("Command execution completed")

            return {
                "output": stdout_str,
                "error": stderr_str
            }
        except Exception as e:
            logging.error(f"Error executing command: {e}")
            raise

    def stop_ssh_connection(self):
        if self.client is None:
            logging.info("SSH connection is not established")
            return

        try:
            self.client.close()
            self.client = None
            logging.info("SSH connection terminated")
        except Exception as e:
            logging.error(f"Error stopping SSH connection: {e}")
            raise