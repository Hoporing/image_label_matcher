import os
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class FileMover:
    def __init__(self, tab):
        """Initialize FileMover"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Setup UI components"""
        Label(self.tab, text="File Mover", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Source folder path
        Label(self.tab, text="Source folder path:").pack(pady=5)
        self.src_folder = StringVar()
        Entry(self.tab, textvariable=self.src_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_src_folder).pack(pady=5)

        # Result folder path
        Label(self.tab, text="Result folder path:").pack(pady=5)
        self.dst_folder = StringVar()
        Entry(self.tab, textvariable=self.dst_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Search string
        Label(self.tab, text="Search string:").pack(pady=5)
        self.search_string = StringVar()
        Entry(self.tab, textvariable=self.search_string, width=50).pack(pady=5)

        # Progress display
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.move_files,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_src_folder(self):
        """Select source folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.src_folder.set(folder)

    def create_result_folder(self):
        """Create destination folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.dst_folder.set(folder)

    def move_files(self):
        """Move files containing search string"""
        src_dir = self.src_folder.get()
        sel_dir = self.dst_folder.get()
        search_string = self.search_string.get()
        dst_dir = os.path.join(sel_dir, search_string)

        if not src_dir or not dst_dir or not search_string:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        try:
            # Create destination folder if it doesn't exist
            if not os.path.exists(dst_dir):
                os.makedirs(dst_dir)

            moved_files = []
            total_file = 0
            for filename in os.listdir(src_dir):
                if search_string in filename:
                    src_path = os.path.join(src_dir, filename)
                    dst_path = os.path.join(dst_dir, filename)

                    # Move file
                    shutil.move(src_path, dst_path)
                    moved_files.append(filename)
                    total_file += 1

            if moved_files:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert(
                    'end', f"Moved files: {total_file} EA\n")
                self.progress_text.insert('end', f"File list:\n")

                for file in moved_files:
                    self.progress_text.insert('end', f"- {file}\n")

                messagebox.showinfo(
                    "Success", "Files have been moved successfully!")
            else:
                messagebox.showinfo("Info", "No matching files found.")

        except Exception as e:
            messagebox.showerror("Error", f"Error moving files: {str(e)}")
