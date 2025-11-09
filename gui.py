"""
GUI Application for DOCX to PDF Converter
Features: Drag-and-drop, batch conversion, progress tracking, file naming options
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
import os
import threading
from pathlib import Path
from converter import DocxToPdfConverter


class ConverterGUI:
    """Main GUI application for DOCX to PDF conversion"""

    def __init__(self, root):
        self.root = root
        self.root.title("Word to PDF Converter - Offline & Secure")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        self.converter = DocxToPdfConverter()
        self.file_list = []  # List of (docx_path, pdf_path) tuples
        self.is_converting = False

        self._setup_ui()
        self._setup_drag_drop()

    def _setup_ui(self):
        """Setup the user interface"""
        # Title
        title_frame = ttk.Frame(self.root, padding="10")
        title_frame.pack(fill=tk.X)

        title_label = ttk.Label(
            title_frame,
            text="📄 Word to PDF Converter",
            font=("Helvetica", 18, "bold")
        )
        title_label.pack()

        subtitle_label = ttk.Label(
            title_frame,
            text="Secure offline conversion • No cloud services • Privacy protected",
            font=("Helvetica", 9),
            foreground="gray"
        )
        subtitle_label.pack()

        # Separator
        ttk.Separator(self.root, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)

        # Drag and Drop Area
        drop_frame = ttk.LabelFrame(self.root, text="Step 1: Add Files", padding="10")
        drop_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.drop_area = tk.Text(
            drop_frame,
            height=8,
            bg="#f0f0f0",
            relief=tk.SUNKEN,
            borderwidth=2,
            font=("Helvetica", 10)
        )
        self.drop_area.pack(fill=tk.BOTH, expand=True)

        drop_text = """
        🎯 Drag & Drop DOCX files here

        Or click 'Browse Files' to select files manually

        Supported: .docx files only
        """
        self.drop_area.insert(tk.END, drop_text)
        self.drop_area.config(state=tk.DISABLED)

        # Browse button
        btn_frame = ttk.Frame(drop_frame)
        btn_frame.pack(fill=tk.X, pady=5)

        ttk.Button(
            btn_frame,
            text="📁 Browse Files",
            command=self._browse_files
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            btn_frame,
            text="🗑 Clear All",
            command=self._clear_files
        ).pack(side=tk.LEFT, padx=5)

        # File List Area
        list_frame = ttk.LabelFrame(self.root, text="Step 2: Selected Files", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Scrollbar for file list
        scroll_frame = ttk.Frame(list_frame)
        scroll_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(scroll_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.file_listbox = tk.Listbox(
            scroll_frame,
            yscrollcommand=scrollbar.set,
            height=8,
            font=("Courier", 9)
        )
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.file_listbox.yview)

        # Remove selected button
        ttk.Button(
            list_frame,
            text="Remove Selected",
            command=self._remove_selected
        ).pack(anchor=tk.E, pady=5)

        # Settings Frame
        settings_frame = ttk.LabelFrame(self.root, text="Step 3: Output Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)

        # Output directory
        dir_frame = ttk.Frame(settings_frame)
        dir_frame.pack(fill=tk.X, pady=5)

        ttk.Label(dir_frame, text="Output Directory:").pack(side=tk.LEFT, padx=5)

        self.output_dir_var = tk.StringVar(value="Same as source")
        self.output_dir_entry = ttk.Entry(dir_frame, textvariable=self.output_dir_var, state="readonly")
        self.output_dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        ttk.Button(
            dir_frame,
            text="Browse",
            command=self._browse_output_dir
        ).pack(side=tk.LEFT, padx=5)

        # Naming options
        naming_frame = ttk.Frame(settings_frame)
        naming_frame.pack(fill=tk.X, pady=5)

        ttk.Label(naming_frame, text="File Naming:").pack(side=tk.LEFT, padx=5)

        self.naming_option = tk.StringVar(value="same")
        ttk.Radiobutton(
            naming_frame,
            text="Same as source",
            variable=self.naming_option,
            value="same"
        ).pack(side=tk.LEFT, padx=5)

        ttk.Radiobutton(
            naming_frame,
            text="Add prefix",
            variable=self.naming_option,
            value="prefix"
        ).pack(side=tk.LEFT, padx=5)

        self.prefix_var = tk.StringVar(value="converted_")
        ttk.Entry(
            naming_frame,
            textvariable=self.prefix_var,
            width=15
        ).pack(side=tk.LEFT, padx=5)

        ttk.Radiobutton(
            naming_frame,
            text="Add suffix",
            variable=self.naming_option,
            value="suffix"
        ).pack(side=tk.LEFT, padx=5)

        self.suffix_var = tk.StringVar(value="_converted")
        ttk.Entry(
            naming_frame,
            textvariable=self.suffix_var,
            width=15
        ).pack(side=tk.LEFT, padx=5)

        # Progress Frame
        progress_frame = ttk.LabelFrame(self.root, text="Step 4: Convert", padding="10")
        progress_frame.pack(fill=tk.X, padx=10, pady=5)

        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100
        )
        self.progress_bar.pack(fill=tk.X, pady=5)

        # Status label
        self.status_var = tk.StringVar(value="Ready to convert")
        self.status_label = ttk.Label(
            progress_frame,
            textvariable=self.status_var,
            font=("Helvetica", 9)
        )
        self.status_label.pack(fill=tk.X)

        # Convert button
        self.convert_btn = ttk.Button(
            progress_frame,
            text="🚀 Start Conversion",
            command=self._start_conversion,
            style="Accent.TButton"
        )
        self.convert_btn.pack(pady=5)

        # Statistics
        stats_frame = ttk.Frame(progress_frame)
        stats_frame.pack(fill=tk.X, pady=5)

        self.stats_var = tk.StringVar(value="Files: 0 | Ready to convert")
        ttk.Label(
            stats_frame,
            textvariable=self.stats_var,
            font=("Helvetica", 9),
            foreground="blue"
        ).pack()

    def _setup_drag_drop(self):
        """Setup drag and drop functionality"""
        self.drop_area.drop_target_register(DND_FILES)
        self.drop_area.dnd_bind('<<Drop>>', self._handle_drop)

    def _handle_drop(self, event):
        """Handle dropped files"""
        files = self.root.tk.splitlist(event.data)
        self._add_files(files)

    def _browse_files(self):
        """Browse for DOCX files"""
        files = filedialog.askopenfilenames(
            title="Select DOCX files",
            filetypes=[("Word Documents", "*.docx"), ("All Files", "*.*")]
        )
        if files:
            self._add_files(files)

    def _add_files(self, file_paths):
        """Add files to the conversion list"""
        added = 0
        for file_path in file_paths:
            # Clean the file path (remove curly braces if present)
            file_path = file_path.strip('{}')

            if not os.path.exists(file_path):
                continue

            if not file_path.lower().endswith('.docx'):
                messagebox.showwarning(
                    "Invalid File",
                    f"Skipping non-DOCX file: {os.path.basename(file_path)}"
                )
                continue

            # Check if already added
            if any(docx == file_path for docx, _ in self.file_list):
                continue

            # Generate output path
            pdf_path = self._generate_output_path(file_path)

            self.file_list.append((file_path, pdf_path))
            self.file_listbox.insert(tk.END, f"{os.path.basename(file_path)} → {os.path.basename(pdf_path)}")
            added += 1

        if added > 0:
            self._update_stats()
            messagebox.showinfo("Files Added", f"Added {added} file(s) for conversion")

    def _generate_output_path(self, docx_path):
        """Generate output PDF path based on naming settings"""
        docx_file = Path(docx_path)
        base_name = docx_file.stem

        # Apply naming option
        if self.naming_option.get() == "prefix":
            pdf_name = f"{self.prefix_var.get()}{base_name}.pdf"
        elif self.naming_option.get() == "suffix":
            pdf_name = f"{base_name}{self.suffix_var.get()}.pdf"
        else:
            pdf_name = f"{base_name}.pdf"

        # Determine output directory
        output_dir = self.output_dir_var.get()
        if output_dir == "Same as source":
            output_dir = docx_file.parent
        else:
            output_dir = Path(output_dir)

        return str(output_dir / pdf_name)

    def _browse_output_dir(self):
        """Browse for output directory"""
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_dir_var.set(directory)

    def _clear_files(self):
        """Clear all files from the list"""
        if self.file_list:
            if messagebox.askyesno("Clear Files", "Remove all files from the list?"):
                self.file_list.clear()
                self.file_listbox.delete(0, tk.END)
                self._update_stats()

    def _remove_selected(self):
        """Remove selected file from the list"""
        selection = self.file_listbox.curselection()
        if selection:
            index = selection[0]
            self.file_listbox.delete(index)
            self.file_list.pop(index)
            self._update_stats()

    def _update_stats(self):
        """Update statistics display"""
        count = len(self.file_list)
        self.stats_var.set(f"Files: {count} | Ready to convert")

    def _update_progress(self, progress, message):
        """Update progress bar and status"""
        self.progress_var.set(progress)
        self.status_var.set(message)

    def _start_conversion(self):
        """Start the conversion process"""
        if not self.file_list:
            messagebox.showwarning("No Files", "Please add DOCX files to convert")
            return

        if self.is_converting:
            messagebox.showwarning("Busy", "Conversion already in progress")
            return

        # Regenerate output paths in case settings changed
        updated_list = []
        for docx_path, _ in self.file_list:
            pdf_path = self._generate_output_path(docx_path)
            updated_list.append((docx_path, pdf_path))
        self.file_list = updated_list

        # Start conversion in a separate thread
        self.is_converting = True
        self.convert_btn.config(state=tk.DISABLED)

        thread = threading.Thread(target=self._convert_files, daemon=True)
        thread.start()

    def _convert_files(self):
        """Convert files (runs in separate thread)"""
        try:
            def progress_callback(progress, message):
                self.root.after(0, self._update_progress, progress, message)

            results = self.converter.batch_convert(self.file_list, progress_callback)

            # Show results
            self.root.after(0, self._show_results, results)

        except Exception as e:
            self.root.after(0, messagebox.showerror, "Error", f"Conversion failed: {str(e)}")

        finally:
            self.is_converting = False
            self.root.after(0, lambda: self.convert_btn.config(state=tk.NORMAL))

    def _show_results(self, results):
        """Show conversion results"""
        message = f"""Conversion Complete!

Total files: {results['total']}
Successful: {results['successful']}
Failed: {results['failed']}
"""

        if results['errors']:
            message += "\n\nErrors:\n"
            for file_path, error in results['errors'][:5]:  # Show first 5 errors
                message += f"• {os.path.basename(file_path)}: {error}\n"

        if results['successful'] > 0:
            messagebox.showinfo("Conversion Complete", message)

            # Ask if user wants to clear the list
            if messagebox.askyesno("Clear List", "Conversion successful! Clear the file list?"):
                self._clear_files()
        else:
            messagebox.showerror("Conversion Failed", message)

        self.status_var.set("Ready to convert")
        self.progress_var.set(0)


def main():
    """Main application entry point"""
    root = TkinterDnD.Tk()

    # Set application icon (if available)
    try:
        # Configure styles
        style = ttk.Style()
        style.theme_use('clam')
    except:
        pass

    app = ConverterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
