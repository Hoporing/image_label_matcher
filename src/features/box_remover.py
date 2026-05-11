import os
import json
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class BoxRemover:
    def __init__(self, tab):
        """Initialize the BoxRemover"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Box Remover", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # JSON path
        Label(self.tab, text="JSON path:").pack(pady=5)
        self.folder = StringVar()
        Entry(self.tab, textvariable=self.folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_folder).pack(pady=5)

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
            self.folder.set(folder)

    def has_box(self, data):
        """Check if box exists"""
        if "annotations" in data:
            for ann in data["annotations"]:
                if "box" in ann:
                    return True
        return False

    def process_files(self):
        """Delete JSON files containing boxes"""
        folder = self.folder.get()
        if not folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select folder")
            return

        json_files = [f for f in os.listdir(folder) if f.endswith('.json')]
        total_files = len(json_files)

        if total_files == 0:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "No JSON files found")
            return

        processed = 0
        removed = 0

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files}")

        for file_name in json_files:
            try:
                file_path = os.path.join(folder, file_name)
                with open(file_path, 'r', encoding='utf-8-sig') as f:
                    data = json.load(f)

                if self.has_box(data):
                    os.remove(file_path)
                    removed += 1

                processed += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files}\n"
                                          f"Processed: {processed}\n"
                                          f"Removed: {removed}")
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
                                  f"Removed: {removed} EA")
        self.tab.update_idletasks()

        messagebox.showinfo("Complete",
                            f"Complete to process!\n"
                            f"Total: {total_files} EA\n"
                            f"Processed: {processed} EA\n"
                            f"Removed: {removed} EA")
