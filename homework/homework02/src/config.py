import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

print(".env loaded (if present)")

api_key_present = os.getenv("API_KEY") is not None

DATA_DIR = Path("../data")
data_dir_env = os.getenv("DATA_DIR", str(DATA_DIR))

print("API_KEY present:", api_key_present)
print("DATA_DIR from env:", data_dir_env)