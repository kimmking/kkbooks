import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools"))
import bookkit

if __name__ == "__main__":
    bookkit.build(HERE, want_pdf=("--pdf" in sys.argv or "-p" in sys.argv))
