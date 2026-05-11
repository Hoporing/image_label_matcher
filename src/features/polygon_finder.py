import os
import json
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class PolygonFinder:
    def __init__(self, tab):
        """Initialize the PolygonFinder"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Polygon Finder", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Input folder path
        Label(self.tab, text="Input folder path:").pack(pady=5)
        self.folder_path = StringVar()
        Entry(self.tab, textvariable=self.folder_path, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_folder).pack(pady=5)

        # Result folder path
        Label(self.tab, text="Result folder path:").pack(pady=5)
        self.result_path = StringVar()
        Entry(self.tab, textvariable=self.result_path, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Progress bar area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.process_files,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_folder(self):
        """Select folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)

    def create_result_folder(self):
        """Create result folder"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "polygon_files"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.result_path.set(result_folder)

    def has_polygon(self, data):
        """Check if JSON data contains polygon"""
        if "annotations" in data:
            for ann in data["annotations"]:
                if "polygon" in ann:
                    return True
        return False

    def process_files(self):
        """Find and copy JSON files containing polygons"""
        folder = self.folder_path.get()
        result_folder = self.result_path.get()

        if not folder or not result_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select all folder paths")
            return

        json_files = [f for f in os.listdir(folder) if f.endswith('.json')]
        total_files = len(json_files)

        if total_files == 0:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert(
                'end', "No JSON files found in the input folder")
            return

        processed = 0
        copied = 0

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files}")

        for file_name in json_files:
            try:
                file_path = os.path.join(folder, file_name)
                with open(file_path, 'r', encoding='utf-8-sig') as f:
                    data = json.load(f)

                if self.has_polygon(data):
                    shutil.copy2(file_path, result_folder)
                    copied += 1

                processed += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files}\n"
                                          f"Processed: {processed}\n"
                                          f"Copied: {copied}")
                self.tab.update_idletasks()

            except Exception as e:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Error processing {file_name}: {str(e)}")
                self.tab.update_idletasks()

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Complete!\n"
                                  f"Total: {total_files} EA\n"
                                  f"Processed: {processed} EA\n"
                                  f"Copied: {copied} EA")
        self.tab.update_idletasks()

        messagebox.showinfo("Complete",
                            f"Complete to process!\n"
                            f"Total: {total_files} EA\n"
                            f"Processed: {processed} EA\n"
                            f"Copied: {copied} EA")

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Processing complete!\n"
                                  f"Total files: {total_files}\n"
                                  f"Copied: {copied} EA")
        messagebox.showinfo("Complete",
                            f"Processing complete!\n"
                            f"Total files: {total_files}\n"
                            f"Copied: {copied}")
