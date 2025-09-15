import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import server

app = server.build_app()
print("FLASK_APP_OK")
