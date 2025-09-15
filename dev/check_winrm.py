import importlib
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

importlib.import_module("deploy_winrm")
print("WINRM_OK")
