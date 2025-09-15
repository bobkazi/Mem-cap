Memory Capture & Retrieval Tool for Windows
A lightweight tool for capturing and retrieving memory images from remote Windows devices with a client-server architecture.

Features
Remote Memory Capture: Capture memory dumps from Windows devices over the network

Centralized Storage: Store memory images on a central server

Web Interface: Browse and download captured memory dumps

Secure Transfers: Encrypted communication between agents and server

Easy Deployment: Script-based deployment to remote devices

Architecture
text
┌─────────────────┐    ┌────────────────────┐    ┌─────────────────┐
│ Remote Windows  │ →  │ Memory Capture     │ →  │ Central Flask   │
│ Devices         │    │ Agent (PowerShell) │    │ Server          │
└─────────────────┘    └────────────────────┘    └─────────────────┘
                                                         ↓
                                                ┌─────────────────┐
                                                │ Web Interface   │
                                                │ for Retrieval   │
                                                └─────────────────┘
Prerequisites
Server Requirements
Python 3.6+

Flask

Paramiko (for deployment)

Client Requirements
Windows devices with PowerShell 5.0+

Administrator privileges on target devices

Procdump from Sysinternals (recommended for better captures)

Installation
Clone or download the tool files

git clone <repository-url>
cd memory-capture-tool
Install Python dependencies

bash
pip install flask paramiko
Download Sysinternals Procdump

Download from: https://docs.microsoft.com/en-us/sysinternals/downloads/procdump

Place procdump.exe in the system PATH or in the same directory as the agent script

Usage
1. Start the Server
bash
python server.py
The server will start on https://localhost:5000

2. Deploy to Remote Devices
Use the deployment script to install the agent on remote Windows devices:

bash
python deploy_agent.py --host 192.168.1.100 --username admin --password pass123 --server https://yourserver:5000/upload
Parameters:

--host: Target device IP or hostname

--username: Administrator username

--password: Password for the account

--server: URL of your capture server

3. Manual Agent Execution
Alternatively, you can manually run the agent on a Windows device:

powershell
# Copy MemoryCaptureAgent.ps1 to the target device
powershell -ExecutionPolicy Bypass -File "MemoryCaptureAgent.ps1" -OutputPath "C:\Temp\memory.dmp" -ServerURL "https://yourserver:5000/upload" -UploadAfterCapture
4. Access the Web Interface
Open your browser and navigate to:

text
http://localhost:5000
From the web interface, you can:

View all captured memory dumps

See file sizes and capture times

Download memory images for analysis

File Structure
text
memory-capture-tool/
├── MemoryCaptureAgent.ps1  # PowerShell agent for Windows
├── server.py               # Flask server for receiving dumps
├── deploy_agent.py         # Deployment script for remote install
├── index.html             # Web interface for browsing dumps
└── memory_dumps/          # Directory where memory images are stored