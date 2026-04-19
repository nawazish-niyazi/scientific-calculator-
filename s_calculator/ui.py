import tkinter as tk
from tkinter import font as tkfont
from functions import CalculatorLogic

class CalculatorUI:
    def __init__(self):
        self.logic = CalculatorLogic()
        self.root = tk.Tk()
        self.root.title("Scientific Calculator")
        self.root.geometry("650x500")
        self.root.resizable(True, True)
        self.is_inverse = False
        
        # Color Palette - Based on target image
        self.bg_color = "#fbf6f3"      # Creamy off-white background
        self.display_bg = "#ffffff"    # Pure white for display
        self.display_border = "#e0e0e0"
        self.text_color_dark = "#1a1a1a"
        self.text_color_blue = "#4257b2"
        
        # Button Colors
        self.color_special_bg = "#dce2f9" # Light blue/lilac for special functions
        self.color_num_bg = "#ffffff"     # White for numbers
        self.color_op_bg = "#dce2f9"      # Basic operators same as special
        self.color_accent_bg = "#4c6ef5"  # Dark blue for Inv and =
        self.color_accent_fg = "#ffffff"  # White text for accent buttons
        
        self.root.configure(bg=self.bg_color)
        
        # Custom Fonts
        self.display_font = tkfont.Font(family="Segoe UI", size=32, weight="normal")
        self.btn_font = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        
        self._create_display()
        self._create_buttons()
    
    def _create_display(self):
        display_container = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=30)
        display_container.pack(fill="x")
        
        self.display_frame = tk.Frame(
            display_container, 
            bg=self.display_bg, 
            highlightthickness=1, 
            highlightbackground=self.display_border,
            padx=5, 
            pady=5
        )
        self.display_frame.pack(fill="x")
        
        self.display_entry = tk.Entry(
            self.display_frame, 
            justify="right",
            font=self.display_font,
            bg=self.display_bg,
            fg=self.text_color_dark,
            borderwidth=0,
            relief="flat",
            insertbackground=self.text_color_dark # Visible cursor
        )
        self.display_entry.insert(0, "0")
        self.display_entry.pack(fill="x", ipady=15)
        
        # Sync Entry content to logic on every change
        self.display_entry.bind("<KeyRelease>", self._on_manual_edit)

    def _on_manual_edit(self, event):
        self.logic.expression = self.display_entry.get()
        self._on_display_change()

    def _on_display_change(self, *args):
        text = self.display_entry.get()
        if len(text) > 25: new_size = 16
        elif len(text) > 18: new_size = 22
        elif len(text) > 12: new_size = 28
        else: new_size = 32
        self.display_font.configure(size=new_size)

    def _create_buttons(self):
        self.button_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=10)
        self.button_frame.pack(fill="both", expand=True)
        
        for i in range(7):
            self.button_frame.columnconfigure(i, weight=1, minsize=80)
        for i in range(5):
            self.button_frame.rowconfigure(i, weight=1, minsize=60)
            
        self.update_button_grid()

    def update_button_grid(self):
        # Clear existing buttons
        for widget in self.button_frame.winfo_children():
            widget.destroy()

        mode_text = "Deg" if self.logic.is_degrees else "Rad"
        
        # Determine labels based on Inverse state
        if not self.is_inverse:
            s, c, t = "sin", "cos", "tan"
            l, lg = "ln", "log"
            sq, pw = "√", "^"
        else:
            s, c, t = "sin⁻¹", "cos⁻¹", "tan⁻¹"
            l, lg = "e^", "10^"
            sq, pw = "x²", "y√x"

        buttons = [
            ("Inv", "inv", self.color_accent_bg if self.is_inverse else self.color_special_bg, self.color_accent_fg if self.is_inverse else self.text_color_blue),
            (mode_text, "mode", self.color_special_bg, self.text_color_blue),
            ("x!", "append", self.color_special_bg, self.text_color_blue),
            ("(", "append", self.color_special_bg, self.text_color_blue),
            (")", "append", self.color_special_bg, self.text_color_blue),
            ("C", "clear", self.color_special_bg, self.text_color_blue),
            ("⌫", "back", self.color_special_bg, self.text_color_blue),
            (l, "func", self.color_special_bg, self.text_color_blue),
            (s, "func", self.color_special_bg, self.text_color_blue),
            ("%", "append", self.color_special_bg, self.text_color_blue),
            ("7", "num", self.color_num_bg, self.text_color_dark),
            ("8", "num", self.color_num_bg, self.text_color_dark),
            ("9", "num", self.color_num_bg, self.text_color_dark),
            ("÷", "op", self.color_op_bg, self.text_color_blue),
            (lg, "func", self.color_special_bg, self.text_color_blue),
            (c, "func", self.color_special_bg, self.text_color_blue),
            (sq, "func", self.color_special_bg, self.text_color_blue),
            ("4", "num", self.color_num_bg, self.text_color_dark),
            ("5", "num", self.color_num_bg, self.text_color_dark),
            ("6", "num", self.color_num_bg, self.text_color_dark),
            ("×", "op", self.color_op_bg, self.text_color_blue),
            (pw, "func", self.color_special_bg, self.text_color_blue),
            (t, "func", self.color_special_bg, self.text_color_blue),
            ("1/x", "val", self.color_special_bg, self.text_color_blue),
            ("1", "num", self.color_num_bg, self.text_color_dark),
            ("2", "num", self.color_num_bg, self.text_color_dark),
            ("3", "num", self.color_num_bg, self.text_color_dark),
            ("−", "op", self.color_op_bg, self.text_color_blue),
            ("Exp", "val", self.color_special_bg, self.text_color_blue),
            ("π", "num", self.color_special_bg, self.text_color_blue),
            ("e", "num", self.color_special_bg, self.text_color_blue),
            ("0", "num", self.color_num_bg, self.text_color_dark),
            (".", "num", self.color_num_bg, self.text_color_dark),
            ("=", "calc", self.color_accent_bg, self.color_accent_fg),
            ("+", "op", self.color_op_bg, self.text_color_blue),
        ]

        for i, (text, btype, bg, fg) in enumerate(buttons):
            row = i // 7
            col = i % 7
            btn_frame = tk.Frame(self.button_frame, bg=self.bg_color, padx=4, pady=4)
            btn_frame.grid(row=row, column=col, sticky="nsew")
            btn = tk.Button(
                btn_frame, text=text, bg=bg, fg=fg, font=self.btn_font, relief="flat",
                borderwidth=0, activebackground=bg, activeforeground=fg, cursor="hand2",
                command=lambda t=text, bt=btype: self._handle_click(t, bt)
            )
            btn.pack(fill="both", expand=True)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#e8f0fe" if b["bg"] == "#ffffff" else b["bg"]))
            btn.bind("<Leave>", lambda e, b=btn, c=bg: b.configure(bg=c))

    def _handle_click(self, text, btype):
        current = self.display_entry.get()
        cursor_pos = self.display_entry.index(tk.INSERT)
        
        if current in ["0", "Error", "Invalid Input", "Divide by Zero Error"] and btype not in ["inv", "mode"]:
            self.display_entry.delete(0, tk.END)
            current = ""
            cursor_pos = 0

        if btype in ["num", "op", "append", "func", "val"]:
            mapping = {
                "√": "sqrt()", "sin": "sin()", "cos": "cos()", "tan": "tan()", "log": "log()", "ln": "ln()",
                "sin⁻¹": "asin()", "cos⁻¹": "acos()", "tan⁻¹": "atan()", "e^": "exp()", "10^": "10^()",
                "x²": "**2", "y√x": "**(1/)",
                "1/x": "1/()", "Exp": "*10^", "x!": "!", "÷": "÷", "×": "×", "−": "−", "^": "^"
            }
            val = mapping.get(text, text)
            
            # Smart auto-multiplication: e.g. 5( -> 5*(,  ππ -> π*π
            if cursor_pos > 0:
                prev_char = current[cursor_pos-1]
                # If previous is a number/constant/bracket and current is start of a function or constant
                # or if previous is a constant/bracket and current is a number
                if (prev_char.isdigit() or prev_char in ["π", "e", ")", "!", "%"]) and \
                   (val[0].isdigit() or val[0] in ["π", "e", "s", "c", "t", "l", "a", "s", "(", "√"]):
                    # Don't auto-multiply if typing a multi-digit number
                    if not (prev_char.isdigit() and val[0].isdigit()):
                        self.display_entry.insert(cursor_pos, "×")
                        cursor_pos += 1

            self.display_entry.insert(cursor_pos, val)
            
            # Smart cursor placement for functions with parentheses
            if val.endswith("()"):
                self.display_entry.icursor(cursor_pos + len(val) - 1)
            elif val.endswith("()"): # Fallback for edge cases
                self.display_entry.icursor(cursor_pos + len(val) - 1)
            elif val == "1/()":
                self.display_entry.icursor(cursor_pos + 3)
            elif val == "sqrt()":
                self.display_entry.icursor(cursor_pos + 5)
            elif val == "**(1/)":
                self.display_entry.icursor(cursor_pos + 5)
            elif val.endswith("()"): 
                self.display_entry.icursor(cursor_pos + len(val) - 1)
            elif "(" in val and val.endswith(")"):
                # General rule: if it contains '(' and ends with ')', put cursor before ')'
                self.display_entry.icursor(cursor_pos + val.rfind(")") )

            self.logic.expression = self.display_entry.get()
            self._on_display_change()
            
        elif btype == "clear":
            self.logic.clear()
            self.display_entry.delete(0, tk.END)
            self.display_entry.insert(0, "0")
            self._on_display_change()
            
        elif btype == "back":
            if cursor_pos > 0:
                self.display_entry.delete(cursor_pos-1, cursor_pos)
                self.logic.expression = self.display_entry.get()
                if not self.display_entry.get():
                    self.display_entry.insert(0, "0")
                self._on_display_change()
            
        elif btype == "mode":
            self.logic.toggle_mode()
            self.update_button_grid()
            
        elif btype == "inv":
            self.is_inverse = not self.is_inverse
            self.update_button_grid()
            
        elif btype == "calc":
            self.logic.expression = current
            result = self.logic.evaluate()
            self.display_entry.delete(0, tk.END)
            self.display_entry.insert(0, result)
            self._on_display_change()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CalculatorUI()
    app.run()
