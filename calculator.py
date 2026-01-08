import customtkinter as ctk
import math
from datetime import datetime
import webbrowser # Feedback link open karne ke liye

# --- Configuration ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# --- Developer Config (Yahan aapka naam set kar diya hai) ---
DEVELOPER_NAME = "Saad"
FEEDBACK_EMAIL = "saad@example.com" # Yahan apni email daal sakte ho

class WindowsCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup - Title Updated with Name
        self.title(f"Calculator - Created by {DEVELOPER_NAME}")
        self.geometry("1100x750")
        self.configure(fg_color="#202020")
        
        # Icon (Optional: Agar future me .ico file ho to yahan laga dena)
        # self.iconbitmap("icon.ico") 

        # Grid Configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Variables
        self.current_expression = ""
        self.display_var = ctk.StringVar(value="0")
        
        # Converter Variables
        self.conv_input_var = ctk.StringVar(value="")
        self.conv_output_var = ctk.StringVar(value="")
        self.current_category = "Length"

        # Date Variables
        self.date_diff_var = ctk.StringVar(value="Enter dates (YYYY-MM-DD)")

        # Programmer Variables
        self.prog_input_var = ctk.StringVar(value="0")
        self.hex_var = ctk.StringVar(value="0")
        self.dec_var = ctk.StringVar(value="0")
        self.oct_var = ctk.StringVar(value="0")
        self.bin_var = ctk.StringVar(value="0")

        # --- Data: Full Conversion Rates ---
        self.unit_data = {
            "Currency": {"USD": 1, "EUR": 0.92, "INR": 83.5, "GBP": 0.78, "JPY": 155.0}, 
            "Volume": {"Milliliters": 1, "Liters": 0.001, "Gallons": 0.000264172, "Cubic Meters": 1e-6, "Cups": 0.00422675},
            "Length": {"Meters": 1, "Kilometers": 0.001, "Centimeters": 100, "Feet": 3.28084, "Inches": 39.3701, "Yards": 1.09361},
            "Weight and mass": {"Kilograms": 1, "Grams": 1000, "Pounds": 2.20462, "Ounces": 35.274, "Tonnes": 0.001},
            "Temperature": ["Celsius", "Fahrenheit", "Kelvin"],
            "Energy": {"Joules": 1, "Kilojoules": 0.001, "Calories": 0.239006, "Kilocalories": 0.000239006, "Electronvolts": 6.242e18},
            "Area": {"Square Meters": 1, "Square Kilometers": 1e-6, "Square Feet": 10.7639, "Acres": 0.000247105, "Hectares": 0.0001},
            "Speed": {"Meters/Second": 1, "Kilometers/Hour": 3.6, "Miles/Hour": 2.23694, "Knots": 1.94384, "Mach": 0.00293858},
            "Time": {"Seconds": 1, "Minutes": 1/60, "Hours": 1/3600, "Days": 1/86400, "Weeks": 1/604800, "Years": 3.171e-8},
            "Power": {"Watts": 1, "Kilowatts": 0.001, "Horsepower": 0.00134102, "BTU/min": 0.056869},
            "Data": {"Bytes": 1, "Kilobytes": 0.001, "Megabytes": 1e-6, "Gigabytes": 1e-9, "Terabytes": 1e-12},
            "Pressure": {"Pascals": 1, "Bar": 1e-5, "PSI": 0.000145038, "Atmospheres": 9.869e-6},
            "Angle": {"Degrees": 1, "Radians": 0.0174533, "Gradians": 1.11111}
        }

        # --- Sidebar ---
        self.sidebar_frame = ctk.CTkScrollableFrame(self, width=220, corner_radius=0, fg_color="#2b2b2b")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        
        # Hamburger Menu
        self.menu_btn = ctk.CTkButton(self.sidebar_frame, text="☰", font=("Segoe UI", 20), 
                                      fg_color="transparent", width=40, anchor="w", hover_color="#3a3a3a")
        self.menu_btn.pack(pady=(10, 20), padx=10, anchor="w")

        # Navigation
        self.create_sidebar_label("Calculator")
        self.create_nav_button("Standard", "standard")
        self.create_nav_button("Scientific", "scientific")
        self.create_nav_button("Graphing", "graphing")
        self.create_nav_button("Programmer", "programmer")
        self.create_nav_button("Date calculation", "date")

        self.create_sidebar_label("Converter")
        for cat in self.unit_data.keys():
            self.create_nav_button(cat, f"conv_{cat}")

        self.create_sidebar_label("Options")
        self.create_nav_button("Settings", "settings")

        # --- BRANDING: Saad Label in Sidebar ---
        ctk.CTkLabel(self.sidebar_frame, text="-----------------", text_color="#404040").pack(pady=(20, 5))
        ctk.CTkLabel(self.sidebar_frame, text=f"Developed by\n{DEVELOPER_NAME}", 
                     font=("Segoe UI", 12, "bold"), text_color="#0067c0").pack(pady=(0, 20))

        # --- Main Content ---
        self.container = ctk.CTkFrame(self, fg_color="#202020", corner_radius=0)
        self.container.grid(row=0, column=1, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Initialize Views
        self.setup_standard_view()
        self.setup_scientific_view()
        self.setup_converter_view()
        self.setup_programmer_view()
        self.setup_date_view()
        self.setup_graphing_view()
        self.setup_settings_view()

        self.select_frame("standard")

    def create_sidebar_label(self, text):
        label = ctk.CTkLabel(self.sidebar_frame, text=text, font=("Segoe UI", 14, "bold"), 
                             text_color="gray", anchor="w")
        label.pack(pady=(15, 5), padx=15, fill="x")

    def create_nav_button(self, text, name):
        btn = ctk.CTkButton(
            self.sidebar_frame, text=text, height=35, corner_radius=4,
            fg_color="transparent", text_color="#e0e0e0",
            hover_color="#3a3a3a", anchor="w",
            font=("Segoe UI", 14),
            command=lambda n=name, t=text: self.handle_nav(n, t)
        )
        btn.pack(pady=1, padx=5, fill="x")

    def handle_nav(self, name, text):
        if name.startswith("conv_"):
            category = text
            self.update_converter_ui(category)
            self.select_frame("converter")
        else:
            self.select_frame(name)

    def select_frame(self, name):
        for frame in self.frames.values():
            frame.grid_forget()
        if name in self.frames:
            self.frames[name].grid(row=0, column=0, sticky="nsew")

    # =========================================================================
    # STANDARD CALCULATOR
    # =========================================================================
    def setup_standard_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["standard"] = frame
        frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        frame.grid_rowconfigure((2, 3, 4, 5, 6, 7), weight=1)

        ctk.CTkLabel(frame, text="Standard", font=("Segoe UI Semibold", 20)).grid(row=0, column=0, sticky="w", padx=20, pady=10)
        
        display = ctk.CTkLabel(frame, textvariable=self.display_var, anchor="e", font=("Segoe UI Semibold", 50))
        display.grid(row=1, column=0, columnspan=4, padx=20, pady=(10, 20), sticky="ew")

        buttons = [
            ('%', 'CE', 'C', '⌫'),
            ('1/x', 'x²', '√x', '/'),
            ('7', '8', '9', '*'),
            ('4', '5', '6', '-'),
            ('1', '2', '3', '+'),
            ('+/-', '0', '.', '=')
        ]
        
        for r, row_vals in enumerate(buttons):
            for c, val in enumerate(row_vals):
                cmd = lambda v=val: self.on_calc_click(v)
                color = "#0067c0" if val == "=" else "#323232"
                ctk.CTkButton(frame, text=val, font=("Segoe UI", 20), fg_color=color, 
                              command=cmd, corner_radius=4).grid(row=r+2, column=c, padx=3, pady=3, sticky="nsew")

    # =========================================================================
    # SCIENTIFIC CALCULATOR
    # =========================================================================
    def setup_scientific_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["scientific"] = frame
        frame.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)
        frame.grid_rowconfigure(list(range(2, 9)), weight=1)

        ctk.CTkLabel(frame, text="Scientific", font=("Segoe UI Semibold", 20)).grid(row=0, column=0, sticky="w", padx=20, pady=10)
        ctk.CTkLabel(frame, textvariable=self.display_var, anchor="e", font=("Segoe UI Semibold", 40)).grid(row=1, column=0, columnspan=5, padx=20, sticky="ew")

        buttons = [
            ('sin', 'cos', 'tan', 'deg', 'mod'),
            ('2nd', 'π', 'e', 'C', '⌫'),
            ('x²', '1/x', '|x|', 'exp', '/'),
            ('√x', '(', ')', 'n!', '*'),
            ('x^y', '7', '8', '9', '-'),
            ('10^x', '4', '5', '6', '+'),
            ('log', '1', '2', '3', '='),
            ('ln', '+/-', '0', '.', '')
        ]
        r_offset = 2
        for r, row_vals in enumerate(buttons):
            for c, val in enumerate(row_vals):
                if val == "": continue
                cmd = lambda v=val: self.on_calc_click(v)
                color = "#323232" if val != "=" else "#0067c0"
                ctk.CTkButton(frame, text=val, font=("Segoe UI", 16), fg_color=color,
                              command=cmd, corner_radius=4).grid(row=r+r_offset, column=c, padx=2, pady=2, sticky="nsew")

    # =========================================================================
    # PROGRAMMER CALCULATOR
    # =========================================================================
    def setup_programmer_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["programmer"] = frame
        frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(frame, text="Programmer", font=("Segoe UI Semibold", 20)).grid(row=0, column=0, sticky="w", padx=20, pady=10)
        
        # Display Input
        ctk.CTkEntry(frame, textvariable=self.prog_input_var, font=("Segoe UI", 40), 
                     justify="right", fg_color="transparent", border_width=0).grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.prog_input_var.trace("w", self.update_programmer_vals)

        # Conversions Grid
        grid_frame = ctk.CTkFrame(frame, fg_color="transparent")
        grid_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        labels = [("HEX", self.hex_var), ("DEC", self.dec_var), ("OCT", self.oct_var), ("BIN", self.bin_var)]
        for i, (name, var) in enumerate(labels):
            ctk.CTkLabel(grid_frame, text=name, font=("Segoe UI", 14, "bold"), width=50, anchor="w").grid(row=i, column=0, pady=5)
            ctk.CTkLabel(grid_frame, textvariable=var, font=("Segoe UI", 14), anchor="w").grid(row=i, column=1, pady=5, padx=10)

        ctk.CTkLabel(frame, text="Type numbers above to convert instantly.", text_color="gray").grid(row=3, column=0, pady=20)

    def update_programmer_vals(self, *args):
        try:
            val = int(self.prog_input_var.get())
            self.hex_var.set(hex(val).upper()[2:])
            self.dec_var.set(str(val))
            self.oct_var.set(oct(val)[2:])
            self.bin_var.set(bin(val)[2:])
        except:
            self.hex_var.set("0") 

    # =========================================================================
    # DATE CALCULATION
    # =========================================================================
    def setup_date_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["date"] = frame
        frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(frame, text="Date Calculation", font=("Segoe UI Semibold", 20)).grid(row=0, column=0, sticky="w", padx=20, pady=10)
        
        ctk.CTkLabel(frame, text="From Date (YYYY-MM-DD):", font=("Segoe UI", 14)).grid(row=1, column=0, sticky="w", padx=40, pady=(20,5))
        self.date1_entry = ctk.CTkEntry(frame, placeholder_text="2025-01-01", width=300)
        self.date1_entry.grid(row=2, column=0, pady=5)
        
        ctk.CTkLabel(frame, text="To Date (YYYY-MM-DD):", font=("Segoe UI", 14)).grid(row=3, column=0, sticky="w", padx=40, pady=(20,5))
        self.date2_entry = ctk.CTkEntry(frame, placeholder_text="2025-12-31", width=300)
        self.date2_entry.grid(row=4, column=0, pady=5)
        
        ctk.CTkButton(frame, text="Calculate Difference", command=self.calc_date_diff, fg_color="#0067c0").grid(row=5, column=0, pady=30)
        
        ctk.CTkLabel(frame, textvariable=self.date_diff_var, font=("Segoe UI", 18, "bold"), text_color="#00aaff").grid(row=6, column=0)

    def calc_date_diff(self):
        try:
            d1 = datetime.strptime(self.date1_entry.get(), "%Y-%m-%d")
            d2 = datetime.strptime(self.date2_entry.get(), "%Y-%m-%d")
            diff = abs((d2 - d1).days)
            self.date_diff_var.set(f"{diff} Days")
        except:
            self.date_diff_var.set("Invalid Format (Use YYYY-MM-DD)")

    # =========================================================================
    # GRAPHING
    # =========================================================================
    def setup_graphing_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["graphing"] = frame
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(frame, text="Graphing (Simple y = f(x))", font=("Segoe UI Semibold", 20)).grid(row=0, column=0, sticky="w", padx=20, pady=10)
        
        self.func_entry = ctk.CTkEntry(frame, placeholder_text="e.g., x**2 or sin(x)", width=400)
        self.func_entry.grid(row=1, column=0, pady=10)
        self.func_entry.bind("<Return>", self.draw_graph)

        self.canvas = ctk.CTkCanvas(frame, bg="#101010", highlightthickness=0)
        self.canvas.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        
        ctk.CTkButton(frame, text="Plot Graph", command=self.draw_graph, fg_color="#0067c0").grid(row=3, column=0, pady=10)

    def draw_graph(self, event=None):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        self.canvas.create_line(0, h/2, w, h/2, fill="gray")
        self.canvas.create_line(w/2, 0, w/2, h, fill="gray")
        
        expr = self.func_entry.get()
        if not expr: return

        points = []
        scale = 20
        
        try:
            for screen_x in range(0, w, 2):
                x = (screen_x - w/2) / scale
                safe_dict = {"x": x, "sin": math.sin, "cos": math.cos, "tan": math.tan, "log": math.log, "pow": math.pow}
                y = eval(expr, {"__builtins__": None}, safe_dict)
                screen_y = h/2 - (y * scale)
                points.append(screen_x)
                points.append(screen_y)
            
            if len(points) > 4:
                self.canvas.create_line(points, fill="#00aaff", width=2)
        except Exception as e:
            self.canvas.create_text(w/2, 20, text="Error in function", fill="red")

    # =========================================================================
    # UNIVERSAL CONVERTER
    # =========================================================================
    def setup_converter_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["converter"] = frame
        frame.grid_columnconfigure(0, weight=1)

        self.conv_title = ctk.CTkLabel(frame, text="Converter", font=("Segoe UI Semibold", 24))
        self.conv_title.grid(row=0, column=0, sticky="w", padx=30, pady=20)

        self.entry_val = ctk.CTkEntry(frame, textvariable=self.conv_input_var, font=("Segoe UI", 30), 
                                      border_width=0, fg_color="transparent", justify="right")
        self.entry_val.grid(row=1, column=0, padx=30, sticky="ew")
        self.entry_val.bind("<KeyRelease>", self.perform_conversion)

        self.drop_from = ctk.CTkComboBox(frame, values=[], font=("Segoe UI", 14), width=200, command=self.perform_conversion)
        self.drop_from.grid(row=2, column=0, padx=30, pady=(0, 30), sticky="e")

        self.lbl_result = ctk.CTkEntry(frame, textvariable=self.conv_output_var, font=("Segoe UI", 30), 
                                       border_width=0, fg_color="transparent", state="readonly", justify="right")
        self.lbl_result.grid(row=3, column=0, padx=30, sticky="ew")

        self.drop_to = ctk.CTkComboBox(frame, values=[], font=("Segoe UI", 14), width=200, command=self.perform_conversion)
        self.drop_to.grid(row=4, column=0, padx=30, pady=(0, 30), sticky="e")

    def update_converter_ui(self, category):
        self.current_category = category
        self.conv_title.configure(text=category)
        self.conv_input_var.set("1")
        
        units = []
        if category == "Temperature":
            units = self.unit_data["Temperature"]
        else:
            units = list(self.unit_data[category].keys())

        self.drop_from.configure(values=units)
        self.drop_to.configure(values=units)
        self.drop_from.set(units[0])
        self.drop_to.set(units[1] if len(units) > 1 else units[0])
        self.perform_conversion()

    def perform_conversion(self, event=None):
        try:
            val_str = self.conv_input_var.get()
            if not val_str:
                self.conv_output_var.set("")
                return
            val = float(val_str)
            cat = self.current_category
            u_from = self.drop_from.get()
            u_to = self.drop_to.get()
            res = 0

            if cat == "Temperature":
                if u_from == u_to: res = val
                elif u_from == "Celsius": res = (val * 9/5) + 32 if u_to == "Fahrenheit" else val + 273.15
                elif u_from == "Fahrenheit": res = (val - 32) * 5/9 if u_to == "Celsius" else (val - 32) * 5/9 + 273.15
                elif u_from == "Kelvin": res = val - 273.15 if u_to == "Celsius" else (val - 273.15) * 9/5 + 32
            else:
                rates = self.unit_data[cat]
                res = val * (rates[u_to] / rates[u_from])

            if abs(res) < 1e-6 and res != 0: self.conv_output_var.set(f"{res:.4e}")
            else: self.conv_output_var.set(f"{res:.4f}")

        except: self.conv_output_var.set("...")

    # =========================================================================
    # SETTINGS & FEEDBACK (UPDATED)
    # =========================================================================
    def setup_settings_view(self):
        frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.frames["settings"] = frame
        frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(frame, text="Settings", font=("Segoe UI", 24, "bold")).grid(row=0, column=0, sticky="w", padx=30, pady=20)

        # Appearance
        ctk.CTkLabel(frame, text="Appearance", font=("Segoe UI", 16, "bold")).grid(row=1, column=0, sticky="w", padx=30, pady=(10,5))
        ctk.CTkLabel(frame, text="App Theme: Dark (System)", text_color="gray").grid(row=2, column=0, sticky="w", padx=30)

        # About - CREDITS ADDED HERE
        ctk.CTkLabel(frame, text="About", font=("Segoe UI", 16, "bold")).grid(row=3, column=0, sticky="w", padx=30, pady=(30,5))
        
        # Updated About Text
        about_text = f"Windows Style Calculator\nVersion 1.0\n\nDeveloped by: {DEVELOPER_NAME}\nDesigned for all Types of Project."
        ctk.CTkLabel(frame, text=about_text, justify="left", font=("Segoe UI", 14), text_color="#e0e0e0").grid(row=4, column=0, sticky="w", padx=30)

        # Feedback
        ctk.CTkLabel(frame, text="Feedback", font=("Segoe UI", 16, "bold")).grid(row=5, column=0, sticky="w", padx=30, pady=(30,5))
        ctk.CTkButton(frame, text=f"Send Feedback to {DEVELOPER_NAME}", command=self.send_feedback, fg_color="#0067c0").grid(row=6, column=0, sticky="w", padx=30, pady=10)

    def send_feedback(self):
        subject = f"Calculator App Feedback for {DEVELOPER_NAME}"
        body = "Hi, I have some feedback..."
        webbrowser.open(f"mailto:{FEEDBACK_EMAIL}?subject={subject}&body={body}")

    # =========================================================================
    # CORE CALC LOGIC
    # =========================================================================
    def on_calc_click(self, value):
        curr = self.current_expression
        if value == "C" or value == "CE": self.current_expression = ""
        elif value == "⌫": self.current_expression = curr[:-1]
        elif value == "=": 
            try:
                expr = self.current_expression.replace('sin', 'math.sin').replace('cos', 'math.cos')\
                    .replace('tan', 'math.tan').replace('log', 'math.log10').replace('ln', 'math.log')\
                    .replace('√x', 'math.sqrt').replace('π', 'math.pi').replace('e', 'math.e')\
                    .replace('^', '**').replace('mod', '%')
                res = eval(expr)
                if isinstance(res, float) and res.is_integer(): res = int(res)
                self.current_expression = str(round(res, 8) if isinstance(res, float) else res)
            except: self.current_expression = "Error"
        elif value == "x²": self.current_expression += "**2"
        elif value == "√x": self.current_expression += "math.sqrt("
        else: self.current_expression += str(value)
        
        self.display_var.set(self.current_expression)

if __name__ == "__main__":
    app = WindowsCalculator()
    app.mainloop()