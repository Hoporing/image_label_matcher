import os
import shutil
from pathlib import Path
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class LabelMatcher:
    def __init__(self, tab):
        """Initialize the LabelMatcher"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Label Matcher", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Image folder path
        Label(self.tab, text="Image folder path:").pack(pady=5)
        self.image_folder = StringVar()
        Entry(self.tab, textvariable=self.image_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_image_folder).pack(pady=5)

        # Label folder path
        Label(self.tab, text="Label folder path:").pack(pady=5)
        self.label_folder = StringVar()
        Entry(self.tab, textvariable=self.label_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_label_folder).pack(pady=5)

        # Result folder path
        Label(self.tab, text="Result folder path:").pack(pady=5)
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

    def select_image_folder(self):
        """Select image folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.image_folder.set(folder)

    def select_label_folder(self):
        """Select label folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.label_folder.set(folder)

    def create_result_folder(self):
        """Create result folder"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "matched_labels"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.result_folder.set(result_folder)

    def process_files(self):
        """Match image and label files"""
        image_folder = self.image_folder.get()
        label_folder = self.label_folder.get()
        result_folder = self.result_folder.get()

        if not image_folder or not label_folder or not result_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select all folder paths")
            self.tab.update_idletasks()
            return

        # Find all image files
        image_files = []
        for ext in ['.jpg', '.jpeg', '.png', '.bmp']:
            image_files.extend(Path(image_folder).glob(f'*{ext}'))
        total_files = len(image_files)

        if total_files == 0:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "No image files found")
            self.tab.update_idletasks()
            return

        processed = 0
        matched = 0

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files}")

        for image_path in image_files:
            try:
                image_name = Path(image_path).stem
                label_path = Path(label_folder) / f'{image_name}.json'

                if label_path.exists():
                    shutil.copy2(label_path, result_folder)
                    matched += 1

                processed += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files} EA\n"
                                          f"Processed: {processed}\n"
                                          f"Matched: {matched}")
                self.tab.update_idletasks()

            except Exception as e:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Error processing {image_path}: {str(e)}")
                self.tab.update_idletasks()

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Processing complete!\n"
                                  f"Total images: {total_files}\n"
                                  f"Matched labels: {matched}")
        messagebox.showinfo("Complete",
                            f"Complete to process!\n"
                            f"Total: {total_files} EA\n"
                            f"Processed: {processed} EA\n"
                            f"Matched: {matched} EA")
