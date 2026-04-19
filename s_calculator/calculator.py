from ui import CalculatorUI

if __name__ == "__main__":
    try:
        app = CalculatorUI()
        app.run()
    except Exception as e:
        print(f"Error starting calculator: {e}")
