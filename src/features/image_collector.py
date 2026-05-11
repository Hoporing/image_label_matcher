import os
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox

IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif']


class ImageCollector:
    def __init__(self, tab):
        """Initialize the ImageCollector"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Image Collector", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Source folder path
        Label(self.tab, text="Source folder path:").pack(pady=5)
        self.source_folder = StringVar()
        Entry(self.tab, textvariable=self.source_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_source_folder).pack(pady=5)

        # Destination folder path
        Label(self.tab, text="Result folder path:").pack(pady=5)
        self.result_folder = StringVar()
        Entry(self.tab, textvariable=self.result_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Progress bar area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.process_videos,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_source_folder(self):
        """Select source folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.source_folder.set(folder)

    def create_result_folder(self):
        """Create destination folder"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "collect_images"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.result_folder.set(result_folder)

    def process_videos(self):
        """Process and collect video files"""
        source_folder = self.source_folder.get()
        dest_folder = self.result_folder.get()

        if not source_folder or not dest_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert(
                'end', "Error: Select both source and destination folders")
            return

        try:
            # Find all image files recursively
            image_files = []
            for root, dirs, files in os.walk(source_folder):
                for file in files:
                    if any(file.lower().endswith(ext) for ext in IMAGE_EXTENSIONS):
                        image_files.append(os.path.join(root, file))

            total_files = len(image_files)
            processed = 0
            copied = 0

            if total_files == 0:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert(
                    'end', "No image files found in the source folder")
                return

            # Copy image files
            for image_file in image_files:
                try:
                    # Copy file directly to result folder
                    filename = os.path.basename(image_file)
                    dest_path = os.path.join(dest_folder, filename)
                    shutil.copy2(image_file, dest_path)
                    copied += 1

                    # Update progress
                    processed += 1
                    self.progress_text.delete(1.0, 'end')
                    self.progress_text.insert('end',
                                              f"Processing video files...\n"
                                              f"Total: {total_files} EA\n"
                                              f"Processed: {processed} EA\n"
                                              f"Copied: {copied} EA")
                    self.tab.update_idletasks()

                except Exception as e:
                    self.progress_text.insert(
                        'end', f"\nError copying {image_file}: {str(e)}")
                    self.tab.update_idletasks()

            # Show completion message
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end',
                                      f"Processing complete!\n"
                                      f"Total video files: {total_files}\n"
                                      f"Copied: {copied} EA")

            messagebox.showinfo("Complete",
                                f"Complete to process!\n"
                                f"Total video files: {total_files}\n"
                                f"Copied: {copied} EA")

        except Exception as e:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', f"Error: {str(e)}")
