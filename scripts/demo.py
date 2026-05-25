import sys
import os

# Add project root to path so we can import src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import run_demo

if __name__ == "__main__":
    print("Executing End-to-End Demo...")
    try:
        run_demo()
        print("\nDemo completed successfully!")
        sys.exit(0)
    except Exception as e:
        print(f"\nDemo failed with error: {e}")
        sys.exit(1)
