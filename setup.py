import subprocess
from database import incidentie_db
from database import pfas_db

subprocess.run(["pip", "install", "pipreqs"], text=True)

subprocess.run(["pipreqs", ".","--ignore",".venv", "--force" ], text=True)

subprocess.run(["pip", "install", "-r", "requirements.txt"], text=True)

incidentie_db.setup_incidentie_database()
pfas_db.setup_pfas_database()

