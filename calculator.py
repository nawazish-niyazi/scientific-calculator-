from ui import CalculatorUI
import sys

if __name__ == "__main__":
    print("Initializing Calculator App...")
    try:
        app = CalculatorUI()
        print("Application Window Initialized.")
        app.run()
    except Exception as e:
        print(f"Error starting calculator: {e}")
        input("Press Enter to exit...")
