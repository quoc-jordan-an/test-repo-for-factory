import subprocess
import sys

def test_goodbye_output():
    result = subprocess.run([sys.executable, "goodbye.py"], capture_output=True, text=True)
    assert result.stdout.strip() == "goodbye"
