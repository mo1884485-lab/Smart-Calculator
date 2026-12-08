import tkinter as tk


def calculate(num1, num2, operator):
    try:
        a = float(num1)
        b = float(num2)
    except (TypeError, ValueError):
        return "Invalid input"

    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0.0:
            return "Error: Division by zero"
        return a / b
    else:
        return "Invalid operator"


def format_result(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


class SmartCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Calculator")
        self.root.geometry("340x460")
        self.root.resizable(False, False)
        self.root.configure(bg="#1E1E2E")

        self.first_number = None
        self.current_operator = None
        self.reset_on_next_input = False

        self.display = tk.Entry(
            root,
            font=("Segoe UI", 22, "bold"),
            justify="right",
            bg="#2D2D44",
            fg="#FFFFFF",
            insertbackground="#FFFFFF",
            bd=0,
            relief="flat",
        )
        self.display.pack(fill="x", padx=14, pady=18, ipady=14)

        self.buttons_frame = tk.Frame(root, bg="#1E1E2E")
        self.buttons_frame.pack(padx=12, pady=6)

        self._create_buttons()

    def _create_buttons(self):
        button_layout = [
            ("C", 0, 0, "#D9534F", "#FFFFFF", self.clear_display),
            ("/", 0, 3, "#FF9500", "#FFFFFF", lambda: self.set_operator("/")),
            ("*", 1, 3, "#FF9500", "#FFFFFF", lambda: self.set_operator("*")),
            ("-", 2, 3, "#FF9500", "#FFFFFF", lambda: self.set_operator("-")),
            ("+", 3, 3, "#FF9500", "#FFFFFF", lambda: self.set_operator("+")),
            ("7", 0, 1, "#363650", "#FFFFFF", lambda: self.press_digit("7")),
            ("8", 0, 2, "#363650", "#FFFFFF", lambda: self.press_digit("8")),
            ("4", 1, 0, "#363650", "#FFFFFF", lambda: self.press_digit("4")),
            ("5", 1, 1, "#363650", "#FFFFFF", lambda: self.press_digit("5")),
            ("6", 1, 2, "#363650", "#FFFFFF", lambda: self.press_digit("6")),
            ("1", 2, 0, "#363650", "#FFFFFF", lambda: self.press_digit("1")),
            ("2", 2, 1, "#363650", "#FFFFFF", lambda: self.press_digit("2")),
            ("3", 2, 2, "#363650", "#FFFFFF", lambda: self.press_digit("3")),
            ("0", 3, 0, "#363650", "#FFFFFF", lambda: self.press_digit("0")),
            (".", 3, 1, "#363650", "#FFFFFF", self.press_dot),
            ("=", 3, 2, "#28A745", "#FFFFFF", self.equals),
        ]

        for text, row, col, bg_color, fg_color, cmd in button_layout:
            btn = tk.Button(
                self.buttons_frame,
                text=text,
                font=("Segoe UI", 15, "bold"),
                width=5,
                height=2,
                bg=bg_color,
                fg=fg_color,
                activebackground="#4A4A6A",
                activeforeground="#FFFFFF",
                bd=0,
                relief="flat",
                command=cmd,
            )
            btn.grid(row=row, column=col, padx=5, pady=5)

    def _prepare_display_for_input(self):
        current_text = self.display.get()
        if self.reset_on_next_input or current_text.startswith("Error") or current_text == "Invalid input":
            self.display.delete(0, tk.END)
            self.reset_on_next_input = False

    def press_digit(self, digit):
        self._prepare_display_for_input()
        self.display.insert(tk.END, digit)

    def press_dot(self):
        self._prepare_display_for_input()
        current_text = self.display.get()
        if "." not in current_text:
            if not current_text:
                self.display.insert(tk.END, "0.")
            else:
                self.display.insert(tk.END, ".")

    def set_operator(self, op):
        value_text = self.display.get().strip()
        if not value_text or value_text.startswith("Error") or value_text == "Invalid input":
            return
        try:
            self.first_number = float(value_text)
            self.current_operator = op
            self.display.delete(0, tk.END)
            self.reset_on_next_input = False
        except ValueError:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Invalid input")

    def equals(self):
        second_text = self.display.get().strip()
        if self.first_number is None or self.current_operator is None or not second_text:
            return

        result = calculate(self.first_number, second_text, self.current_operator)
        self.display.delete(0, tk.END)

        if isinstance(result, str) and (result.startswith("Error") or result.startswith("Invalid")):
            self.display.insert(0, result)
        else:
            self.display.insert(0, format_result(result))

        self.first_number = None
        self.current_operator = None
        self.reset_on_next_input = True

    def clear_display(self):
        self.first_number = None
        self.current_operator = None
        self.reset_on_next_input = False
        self.display.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = SmartCalculatorGUI(root)
    root.mainloop()