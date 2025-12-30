import tkinter as tk
from tkinter import messagebox, scrolledtext
from src.secuport import firewall_tester  # Correct import path

def run_scan():
    target = target_entry.get()
    ports = ports_entry.get()
    
    try:
        # Clear previous output
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, f"Scanning {target} on ports {ports}...\n\n")
        
        # Redefine a custom version of scan_ports to capture output
        class OutputCatcher:
            def __init__(self, text_widget):
                self.text_widget = text_widget
            
            def write(self, message):
                self.text_widget.insert(tk.END, message)
                self.text_widget.see(tk.END)  # Auto-scroll

            def flush(self):
                pass  # Required for file-like object
            
        catcher = OutputCatcher(output_text)

        # Redirect print to our text widget
        import sys
        original_stdout = sys.stdout
        sys.stdout = catcher
        
        firewall_tester.scan_ports(target, ports)
        
        # Restore print
        sys.stdout = original_stdout
        
    except Exception as e:
        sys.stdout = original_stdout  # Always restore even on error
        messagebox.showerror("Error", str(e))

# Create main window
root = tk.Tk()
root.title("SecuPort Firewall Tester")
root.geometry("600x500")  # Wider window

# Target input
tk.Label(root, text="Target IP:").pack(pady=(10, 0))
target_entry = tk.Entry(root, width=50)
target_entry.pack()
target_entry.insert(0, "127.0.0.1")

# Ports input
tk.Label(root, text="Ports (e.g. 79-81):").pack(pady=(10, 0))
ports_entry = tk.Entry(root, width=50)
ports_entry.pack()
ports_entry.insert(0, "79-81")

# Run button
tk.Button(root, text="Run Scan", command=run_scan, bg="#4CAF50", fg="white", padx=10, pady=5).pack(pady=15)

# Output box
output_text = scrolledtext.ScrolledText(root, width=70, height=20)
output_text.pack(padx=10, pady=10)

root.mainloop()
