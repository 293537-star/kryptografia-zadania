import hashlib
import hmac
import base64
from datetime import datetime

key = b"moj_tajny_klucz"
input_file = "dokument.txt"

with open(input_file, "rb") as f:
    data = f.read()

podpis = hmac.new(key, data, hashlib.sha256).digest()
podpis_b64 = base64.b64encode(podpis).decode()

with open(input_file + ".sig", "w") as f:
    f.write(f"File: {input_file}\n")
    f.write(f"Time: {datetime.now()}\n")
    f.write(f"Signature: {podpis_b64}\n")

print(f"Signature saved to {input_file}.sig")
print(f"Signature: {podpis_b64}")
