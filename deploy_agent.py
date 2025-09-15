from __future__ import annotations

import os
import posixpath
import time
from typing import Dict, Any

import paramiko


def deploy_and_capture(
    host: str,
    username: str,
    password: str,
    server_upload_url: str,
    process_name: str = "lsass",
    insecure: bool = False,
    timeout_s: int = 1800,
) -> Dict[str, Any]:
    """
    Deploys the PowerShell agent over SSH and initiates a memory capture on the remote host.

    Returns a dict with keys: ok, stdout, stderr, exit_status
    """

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=host,
            username=username,
            password=password,
            allow_agent=False,
            look_for_keys=False,
            timeout=30,
        )

        sftp = client.open_sftp()
        try:
            remote_home = sftp.normalize(".")
        except Exception:
            remote_home = "."

        remote_script = posixpath.join(remote_home, "MemoryCaptureAgent.ps1")
        local_script = os.path.join(os.path.dirname(__file__), "MemoryCaptureAgent.ps1")

        sftp.put(local_script, remote_script)
        sftp.close()

        # Build PowerShell command. Use $HOME so path resolves correctly under Windows OpenSSH.
        # Let the agent choose OutputPath default. Pass upload URL so the agent pushes the dump back.
        ts = time.strftime("%Y%m%d_%H%M%S")
        cmd = [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy", "Bypass",
            "-File", "$HOME/MemoryCaptureAgent.ps1",
            "-ServerURL", server_upload_url,
            "-UploadAfterCapture",
            "-ProcessName", process_name,
        ]
        if insecure and server_upload_url.lower().startswith("https://"):
            cmd.append("-Insecure")

        # Quote safely for remote exec without an extra shell
        command = " ".join(_quote(c) for c in cmd)

        stdin, stdout, stderr = client.exec_command(command, get_pty=True, timeout=timeout_s)

        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        exit_status = stdout.channel.recv_exit_status()

        return {
            "ok": exit_status == 0,
            "stdout": out,
            "stderr": err,
            "exit_status": exit_status,
        }
    finally:
        try:
            client.close()
        except Exception:
            pass


def _quote(s: str) -> str:
    if not s:
        return "\"\""
    if any(ch.isspace() or ch in "'\"`$" for ch in s):
        # Use double quotes and escape embedded quotes
        return '"' + s.replace('"', '\\"') + '"'
    return s

