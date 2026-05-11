import os
import json
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class ImageFinder:
    def __init__(self, tab):
        """Initialize the ImageFinder"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Image Finder", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # JSON folder path
        Label(self.tab, text="JSON path:").pack(pady=5)
        self.json_folder = StringVar()
        Entry(self.tab, textvariable=self.json_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_json_folder).pack(pady=5)

        # Image folder path
        Label(self.tab, text="Image path:").pack(pady=5)
        self.image_folder = StringVar()
        Entry(self.tab, textvariable=self.image_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_image_folder).pack(pady=5)

        # Result folder path
        Label(self.tab, text="Result path:").pack(pady=5)
        self.result_folder = StringVar()
        Entry(self.tab, textvariable=self.result_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Progress bar area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.process_files,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_json_folder(self):
        """Select JSON folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.json_folder.set(folder)

    def select_image_folder(self):
        """Select image folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.image_folder.set(folder)

    def create_result_folder(self):
        """Create result folder"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "found_images"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.result_folder.set(result_folder)

    def get_image_filename(self, json_filename):
        """Find image file"""
        base_name = os.path.splitext(json_filename)[0]
        image_folder = self.image_folder.get()

        # Support multiple extensions
        for ext in ['.jpg', '.jpeg', '.png', '.bmp']:
            image_path = os.path.join(image_folder, base_name + ext)
            if os.path.exists(image_path):
                return image_path
        return None

    def process_files(self):
        """Process image files"""
        json_folder = self.json_folder.get()
        image_folder = self.image_folder.get()
        result_folder = self.result_folder.get()

        if not json_folder or not image_folder or not result_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select all folder paths")
            return

        json_files = [f for f in os.listdir(
            json_folder) if f.endswith('.json')]
        total_files = len(json_files)

        if total_files == 0:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "No JSON files found")
            return

        processed = 0
        copied = 0

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files}")

        for file_name in json_files:
            try:
                file_path = os.path.join(json_folder, file_name)
                image_path = self.get_image_filename(
                    os.path.basename(file_path))

                if image_path:
                    shutil.copy2(image_path, result_folder)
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
