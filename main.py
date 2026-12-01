"""Start the terminal app:  python main.py"""
from app import run

# Run the menu when this file is executed directly.
# Ctrl+C or end of input exits cleanly instead of showing an error.
if __name__ == "__main__":
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
