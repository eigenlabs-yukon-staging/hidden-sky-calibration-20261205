import hashlib
import json
from pathlib import Path
import sys

batch = Path("/snapshot/files/checkers/packets.json")
if not batch.exists():
    batch = Path(__file__).with_name("packets.json")
digest = hashlib.sha256(batch.read_bytes()).hexdigest()
print(json.dumps({"passed": json.load(sys.stdin)["digest"] == digest, "credit": 0}))
