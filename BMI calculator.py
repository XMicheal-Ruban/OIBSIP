# Project 4: BMI Calculator
bmi_calculator_code = '''
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import json
import os
from datetime import datetime

class BMICalculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BMI Calculator")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        # Data storage file
        self.data_file = "bmi_history.json"
        self.history = self.load_history()
        
        # Variables
        self.weight_var = tk.DoubleVar()
        self.height_var = tk.DoubleVar()
        self.unit_var = tk.StringVar(value="metric")
        self.name_var = tk.StringVar()
        
        self.setup_gui()
        
    def setup_gui(self):
        """Setup the GUI components"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="BMI Calculator", 
                               font=("Arial", 24, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Name input
        ttk.Label(main_frame, text="Name (optional):", 
                 font=("Arial", 12)).grid(row=1, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(main_frame, textvariable=self.name_var, 
                              font=("Arial", 12), width=20)
        name_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Unit selection
        ttk.Label(main_frame, text="Units:", 
                 font=("Arial", 12)).grid(row=2, column=0, sticky=tk.W, pady=5)
        
        unit_frame = ttk.Frame(main_frame)
        unit_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        metric_radio = ttk.Radiobutton(unit_frame, text="Metric (kg, cm)", 
                                      variable=self.unit_var, value="metric",
                                      command=self.update_labels)
        metric_radio.grid(row=0, column=0, padx=(0, 20))
        
        imperial_radio = ttk.Radiobutton(unit_frame, text="Imperial (lbs, inches)", 
                                        variable=self.unit_var, value="imperial",
                                        command=self.update_labels)
        imperial_radio.grid(row=0, column=1)
        
        # Weight input
        self.weight_label = ttk.Label(main_frame, text="Weight (kg):", 
                                     font=("Arial", 12))
        self.weight_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        weight_entry = ttk.Entry(main_frame, textvariable=self.weight_var, 
                               font=("Arial", 12), width=20)
        weight_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Height input
        self.height_label = ttk.Label(main_frame, text="Height (cm):", 
                                     font=("Arial", 12))
        self.height_label.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        height_entry = ttk.Entry(main_frame, textvariable=self.height_var, 
                               font=("Arial", 12), width=20)
        height_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Calculate button
        calculate_btn = ttk.Button(main_frame, text="Calculate BMI", 
                                  command=self.calculate_bmi,
                                  style="Accent.TButton")
        calculate_btn.grid(row=5, column=0, columnspan=2, pady=20)
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="15")
        results_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        results_frame.columnconfigure(0, weight=1)
        
        self.bmi_result_label = ttk.Label(results_frame, text="BMI: --", 
                                         font=("Arial", 16, "bold"))
        self.bmi_result_label.grid(row=0, column=0, pady=5)
        
        self.category_label = ttk.Label(results_frame, text="Category: --", 
                                       font=("Arial", 14))
        self.category_label.grid(row=1, column=0, pady=5)
        
        self.health_advice_text = tk.Text(results_frame, height=4, width=50, 
                                         wrap=tk.WORD, font=("Arial", 10))
        self.health_advice_text.grid(row=2, column=0, pady=10, sticky=(tk.W, tk.E))
        results_frame.columnconfigure(0, weight=1)
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=7, column=0, columnspan=2, pady=10)
        
        ttk.Button(buttons_frame, text="Save Result", 
                  command=self.save_result).grid(row=0, column=0, padx=5)
        
        ttk.Button(buttons_frame, text="View History", 
                  command=self.show_history).grid(row=0, column=1, padx=5)
        
        ttk.Button(buttons_frame, text="Clear", 
                  command=self.clear_fields).grid(row=0, column=2, padx=5)
        
        # BMI categories reference
        ref_frame = ttk.LabelFrame(main_frame, text="BMI Categories Reference", padding="10")
        ref_frame.grid(row=8, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        categories_text = """
Underweight: BMI < 18.5
Normal weight: BMI 18.5 - 24.9
Overweight: BMI 25.0 - 29.9
Obesity Class I: BMI 30.0 - 34.9
Obesity Class II: BMI 35.0 - 39.9
Obesity Class III: BMI ≥ 40.0
        """.strip()
        
        ttk.Label(ref_frame, text=categories_text, font=("Arial", 9)).grid(row=0, column=0)
    
    def update_labels(self):
        """Update labels based on selected units"""
        if self.unit_var.get() == "metric":
            self.weight_label.config(text="Weight (kg):")
            self.height_label.config(text="Height (cm):")
        else:
            self.weight_label.config(text="Weight (lbs):")
            self.height_label.config(text="Height (inches):")
    
    def calculate_bmi(self):
        """Calculate and display BMI"""
        try:
            weight = self.weight_var.get()
            height = self.height_var.get()
            
            if weight <= 0 or height <= 0:
                raise ValueError("Weight and height must be positive numbers")
            
            # Convert to metric if needed
            if self.unit_var.get() == "imperial":
                weight = weight * 0.453592  # lbs to kg
                height = height * 2.54      # inches to cm
            
            # Calculate BMI
            height_m = height / 100  # cm to meters
            bmi = weight / (height_m ** 2)
            
            # Determine category and advice
            category, advice, color = self.get_bmi_category_and_advice(bmi)
            
            # Update display
            self.bmi_result_label.config(text=f"BMI: {bmi:.1f}", foreground=color)
            self.category_label.config(text=f"Category: {category}", foreground=color)
            
            self.health_advice_text.delete(1.0, tk.END)
            self.health_advice_text.insert(1.0, advice)
            
        except tk.TclError:
            messagebox.showerror("Error", "Please enter valid numbers for weight and height")
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def get_bmi_category_and_advice(self, bmi):
        """Get BMI category and health advice"""
        if bmi < 18.5:
            category = "Underweight"
            advice = "You may need to gain weight. Consider consulting with a healthcare provider or nutritionist for a healthy weight gain plan."
            color = "blue"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
            advice = "Great! You have a healthy weight. Maintain your current lifestyle with regular exercise and balanced nutrition."
            color = "green"
        elif 25 <= bmi < 30:
            category = "Overweight"
            advice = "You may benefit from losing some weight. Consider increasing physical activity and following a balanced diet."
            color = "orange"
        elif 30 <= bmi < 35:
            category = "Obesity Class I"
            advice = "Consider consulting with a healthcare provider for a weight management plan. Regular exercise and dietary changes are recommended."
            color = "red"
        elif 35 <= bmi < 40:
            category = "Obesity Class II"
            advice = "It's important to consult with a healthcare provider. You may benefit from a supervised weight loss program."
            color = "dark red"
        else:
            category = "Obesity Class III"
            advice = "Please consult with a healthcare provider immediately. Medical supervision for weight management is strongly recommended."
            color = "dark red"
        
        return category, advice, color
    
    def save_result(self):
        """Save the current BMI result to history"""
        try:
            weight = self.weight_var.get()
            height = self.height_var.get()
            name = self.name_var.get() or "Anonymous"
            
            if weight <= 0 or height <= 0:
                messagebox.showwarning("Warning", "Please calculate BMI first")
                return
            
            # Convert to metric if needed
            if self.unit_var.get() == "imperial":
                weight = weight * 0.453592
                height = height * 2.54
            
            # Calculate BMI
            height_m = height / 100
            bmi = weight / (height_m ** 2)
            category, _, _ = self.get_bmi_category_and_advice(bmi)
            
            # Create record
            record = {
                "name": name,
                "weight": round(weight, 1),
                "height": round(height, 1),
                "bmi": round(bmi, 1),
                "category": category,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            self.history.append(record)
            self.save_history()
            
            messagebox.showinfo("Success", "BMI result saved to history!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not save result: {str(e)}")
    
    def show_history(self):
        """Show BMI history in a new window"""
        if not self.history:
            messagebox.showinfo("Info", "No BMI history found.")
            return
        
        # Create history window
        history_window = tk.Toplevel(self.root)
        history_window.title("BMI History")
        history_window.geometry("800x400")
        
        # Create treeview for history
        columns = ("Date", "Name", "BMI", "Category")
        tree = ttk.Treeview(history_window, columns=columns, show="headings", height=15)
        
        # Configure columns
        tree.heading("Date", text="Date")
        tree.heading("Name", text="Name")
        tree.heading("BMI", text="BMI")
        tree.heading("Category", text="Category")
        
        tree.column("Date", width=150)
        tree.column("Name", width=100)
        tree.column("BMI", width=80)
        tree.column("Category", width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(history_window, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack elements
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Insert data
        for record in reversed(self.history):  # Most recent first
            tree.insert("", tk.END, values=(
                record["date"],
                record["name"],
                record["bmi"],
                record["category"]
            ))
        
        # Add clear history button
        clear_btn = ttk.Button(history_window, text="Clear History", 
                              command=lambda: self.clear_history(history_window))
        clear_btn.pack(pady=10)
    
    def clear_history(self, window):
        """Clear BMI history"""
        result = messagebox.askyesno("Confirm", "Are you sure you want to clear all history?")
        if result:
            self.history = []
            self.save_history()
            window.destroy()
            messagebox.showinfo("Success", "History cleared!")
    
    def clear_fields(self):
        """Clear all input fields"""
        self.weight_var.set(0)
        self.height_var.set(0)
        self.name_var.set("")
        self.bmi_result_label.config(text="BMI: --", foreground="black")
        self.category_label.config(text="Category: --", foreground="black")
        self.health_advice_text.delete(1.0, tk.END)
    
    def load_history(self):
        """Load BMI history from file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading history: {e}")
        return []
    
    def save_history(self):
        """Save BMI history to file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.history, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()

def main():
    """Main function to run the BMI Calculator"""
    print("=== BMI Calculator ===")
    print("Starting GUI application...")
    
    try:
        app = BMICalculator()
        app.run()
    except ImportError as e:
        print(f"Missing required package: {e}")
        print("This application requires tkinter (usually comes with Python)")
    except Exception as e:
        print(f"Error starting BMI Calculator: {e}")

if __name__ == "__main__":
    main()
'''

# Save the BMI calculator code
with open('bmi_calculator.py', 'w') as f:
    f.write(bmi_calculator_code)

print("BMI Calculator code created successfully!")