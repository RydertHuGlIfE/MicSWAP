import subprocess
import shutil
import sys
from time import sleep 
import os 


terminal = shutil.which("kitty")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def setup_adb_reverse():
    #pc reverse port
    adb = shutil.which("adb")

    result = subprocess.run(
        [adb, "reverse", "tcp:50005", "tcp:50005"],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print("failed")
        return False

    print("Success")
    return True

def run_audiobackend(terminal):
    if terminal:
        subprocess.Popen([
            terminal, "--", sys.executable, "-c",
            "from audiobackend import main; main()"
        ], cwd=BASE_DIR)
        

def run_pccomp(terminal):
    if terminal:
        subprocess.Popen([
            terminal, "--", sys.executable, "-c",
            "from pccomp import main; main()"

        ],cwd=BASE_DIR)


if __name__ == "__main__":
    setup_adb_reverse()
    run_audiobackend(terminal)
    sleep(1)
    run_pccomp(terminal)
