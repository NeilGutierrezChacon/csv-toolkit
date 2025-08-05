import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext, simpledialog
import pandas as pd
import os
import math

class CSVToolkit:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CSV-Toolkit")
        self.root.geometry("800x600")
        
        # Default delimiter
        self.selected_delimiter = tk.StringVar(value=",")
        self.current_df = None
        self.current_file_path = None
        
        self.setup_menu()
        self.setup_ui()
    
    def setup_menu(self):
        """Setup the menu bar with toolkits"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Load CSV", command=self.load_csv)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Split File", command=self.split_file_tool)
    
    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')
        
        # Title
        title_label = tk.Label(main_frame, text="CSV Toolkit", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Create left and right frames
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side='left', fill='y', padx=(0, 20))
        
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Delimiter selection frame (left side)
        delimiter_frame = tk.LabelFrame(left_frame, text="File Delimiter", padx=10, pady=10)
        delimiter_frame.pack(fill='x', pady=(0, 20))
        
        # Delimiter options
        delimiters = [
            ("Comma (,)", ","),
            ("Semicolon (;)", ";"),
            ("Tab", "\t"),
            ("Pipe (|)", "|"),
            ("Space", " "),
            ("Custom", "custom")
        ]
        
        for i, (text, value) in enumerate(delimiters):
            rb = tk.Radiobutton(delimiter_frame, text=text, variable=self.selected_delimiter, 
                              value=value, anchor='w')
            rb.pack(anchor='w', pady=2)
        
        # Custom delimiter entry
        self.custom_delimiter_var = tk.StringVar()
        self.custom_entry = tk.Entry(delimiter_frame, textvariable=self.custom_delimiter_var, 
                                   state='disabled', width=10)
        self.custom_entry.pack(anchor='w', pady=(5, 0))
        
        # Bind custom delimiter selection
        self.selected_delimiter.trace('w', self.on_delimiter_change)
        
        # Load button (left side)
        load_btn = tk.Button(left_frame, text="Select CSV File", command=self.load_csv,
                           font=("Arial", 12), padx=20, pady=10)
        load_btn.pack(pady=20)
        
        # File info (left side)
        self.file_info_label = tk.Label(left_frame, text="No file selected", 
                                       wraplength=200, justify='left')
        self.file_info_label.pack(pady=10)
        
        # Tools section (left side)
        tools_frame = tk.LabelFrame(left_frame, text="Available Tools", padx=10, pady=10)
        tools_frame.pack(fill='x', pady=(20, 0))
        
        # Split file button
        split_btn = tk.Button(tools_frame, text="Split File", command=self.split_file_tool,
                            font=("Arial", 10), padx=15, pady=5)
        split_btn.pack(fill='x', pady=2)
        
        # Preview frame (right side)
        preview_frame = tk.LabelFrame(right_frame, text="File Preview (First 5 lines)", padx=10, pady=10)
        preview_frame.pack(fill='both', expand=True)
        
        # Preview text widget
        self.preview_text = scrolledtext.ScrolledText(preview_frame, wrap=tk.WORD, 
                                                    width=60, height=20, font=("Consolas", 10))
        self.preview_text.pack(fill='both', expand=True)
        
        # Initially disable preview
        self.preview_text.config(state='disabled')
    
    def on_delimiter_change(self, *args):
        """Enable/disable custom delimiter entry based on selection"""
        if self.selected_delimiter.get() == "custom":
            self.custom_entry.config(state='normal')
        else:
            self.custom_entry.config(state='disabled')
            self.custom_delimiter_var.set("")
    
    def get_delimiter(self):
        """Get the currently selected delimiter"""
        if self.selected_delimiter.get() == "custom":
            return self.custom_delimiter_var.get()
        return self.selected_delimiter.get()
    
    def update_preview(self, df):
        """Update the preview text widget with the first 5 lines of the dataframe"""
        self.preview_text.config(state='normal')
        self.preview_text.delete(1.0, tk.END)
        
        if df is not None and not df.empty:
            # Get first 5 rows
            preview_df = df.head(5)
            
            # Convert to string with proper formatting
            preview_str = preview_df.to_string(index=False, max_cols=None, max_colwidth=30)
            
            # Add column names as header
            header = " | ".join(df.columns)
            separator = "-" * len(header)
            
            full_preview = f"Columns: {header}\n{separator}\n{preview_str}"
            
            self.preview_text.insert(tk.END, full_preview)
        else:
            self.preview_text.insert(tk.END, "No data to preview")
        
        self.preview_text.config(state='disabled')
    
    def split_file_tool(self):
        """Tool to split the current CSV file into multiple parts"""
        if self.current_df is None:
            messagebox.showwarning("No File Loaded", "Please load a CSV file first.")
            return
        
        # Ask user for number of parts
        num_parts = simpledialog.askinteger("Split File", 
                                          f"Enter number of parts to split the file into (max {len(self.current_df)}):",
                                          minvalue=2, maxvalue=len(self.current_df))
        
        if num_parts is None:  # User cancelled
            return
        
        # Ask user for output directory
        output_dir = filedialog.askdirectory(title="Select output directory for split files")
        if not output_dir:  # User cancelled
            return
        
        try:
            # Calculate rows per part
            total_rows = len(self.current_df)
            rows_per_part = math.ceil(total_rows / num_parts)
            
            # Get base filename without extension
            base_filename = os.path.splitext(os.path.basename(self.current_file_path))[0]
            
            # Split and save files
            for i in range(num_parts):
                start_idx = i * rows_per_part
                end_idx = min((i + 1) * rows_per_part, total_rows)
                
                # Create split dataframe
                split_df = self.current_df.iloc[start_idx:end_idx]
                
                # Create output filename
                output_filename = f"{base_filename}_part_{i+1:03d}.csv"
                output_path = os.path.join(output_dir, output_filename)
                
                # Save with current delimiter
                delimiter = self.get_delimiter()
                split_df.to_csv(output_path, index=False, sep=delimiter)
            
            messagebox.showinfo("Split Complete", 
                              f"File successfully split into {num_parts} parts:\n"
                              f"• Each part has approximately {rows_per_part} rows\n"
                              f"• Files saved to: {output_dir}\n"
                              f"• Delimiter used: '{delimiter}'")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to split file:\n{e}")
    
    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if file_path:
            try:
                delimiter = self.get_delimiter()
                if not delimiter:
                    messagebox.showerror("Error", "Please select a delimiter or enter a custom one.")
                    return
                
                self.current_df = pd.read_csv(file_path, delimiter=delimiter)
                self.current_file_path = file_path
                
                # Update file info
                file_info = f"File: {file_path.split('/')[-1]}\n"
                file_info += f"Rows: {len(self.current_df)}\n"
                file_info += f"Columns: {len(self.current_df.columns)}\n"
                file_info += f"Delimiter: '{delimiter}'"
                self.file_info_label.config(text=file_info)
                
                # Update preview
                self.update_preview(self.current_df)
                
                messagebox.showinfo("Archivo Cargado", 
                                  f"CSV cargado correctamente con {len(self.current_df)} filas y {len(self.current_df.columns)} columnas.\n"
                                  f"Delimiter usado: '{delimiter}'")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")
                self.current_df = None
                self.current_file_path = None
                self.file_info_label.config(text="No file selected")
                self.preview_text.config(state='normal')
                self.preview_text.delete(1.0, tk.END)
                self.preview_text.config(state='disabled')
    
    def run(self):
        self.root.mainloop()

def launch_app():
    app = CSVToolkit()
    app.run()
