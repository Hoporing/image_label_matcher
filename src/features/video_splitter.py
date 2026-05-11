import os
import json
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class VideoSplitter:
    def __init__(self, tab):
        """Initialize the VideoSplitter"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Video Splitter", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Source folder path
        Label(self.tab, text="Source folder path:").pack(pady=5)
        self.src_folder = StringVar()
        Entry(self.tab, textvariable=self.src_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_src_folder).pack(pady=5)

        # Destination folder path
        Label(self.tab, text="Result folder path:").pack(pady=5)
        self.dst_folder = StringVar()
        Entry(self.tab, textvariable=self.dst_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Progress bar area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.process_files,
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
            folder_name = "split_by_video"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.dst_folder.set(result_folder)

    def process_files(self):
        """Organize files by video"""
        src_folder = self.src_folder.get()
        dst_folder = self.dst_folder.get()

        if not src_folder or not dst_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select all folder paths")
            return

        # Get all files in folder
        files = os.listdir(src_folder)
        total_files = len(files)

        if total_files == 0:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "No files found")
            return

        processed = 0
        copied = 0
        invalid_files = []
        video_folders = set()

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files} EA")
        self.tab.update_idletasks()

        # Process files
        for file_name in files:
            try:
                file_path = os.path.join(src_folder, file_name)

                # Skip if not JPG file
                if not file_name.lower().endswith(('.jpg', '.jpeg', '.png')):
                    invalid_files.append(file_name)
                    continue

                # Extract video ID from filename
                # Example: "20250515_123456-01-001-MF001.json" -> video ID: "01"
                parts = file_name.split('-')
                if len(parts) < 2:
                    invalid_files.append(file_name)
                    continue

                # Get second part between hyphens
                video_info = parts[1].split('MF')
                if len(video_info) < 2:
                    invalid_files.append(file_name)
                    continue

                video_id = video_info[0]

                # Create video-specific folder
                video_folder = os.path.join(dst_folder, video_id)
                os.makedirs(video_folder, exist_ok=True)
                video_folders.add(video_id)

                # Copy file to video-specific folder
                dst_path = os.path.join(video_folder, file_name)
                shutil.copy2(file_path, dst_path)
                copied += 1

                processed += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files} EA\n"
                                          f"Processed: {processed} EA\n"
                                          f"Copied: {copied} EA\n"
                                          f"Video folders: {len(video_folders)}")
                self.tab.update_idletasks()

            except Exception as e:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Error processing {file_name}: {str(e)}")
                self.tab.update_idletasks()

        # Show summary
        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Complete!\n"
                                  f"Total: {total_files} EA\n"
                                  f"Processed: {processed} EA\n"
                                  f"Copied: {copied} EA\n"
                                  f"Video folders: {len(video_folders)}\n"
                                  f"Invalid files: {len(invalid_files)}")
        self.tab.update_idletasks()

        # Show message box with summary
        messagebox.showinfo("Complete",
                            f"Complete to process!\n"
                            f"Total: {total_files} EA\n"
                            f"Processed: {processed} EA\n"
                            f"Copied: {copied} EA\n"
                            f"Video folders: {len(video_folders)}\n"
                            f"Invalid files: {len(invalid_files)}")
