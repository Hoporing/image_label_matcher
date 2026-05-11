import os
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class FileRenamer:
    def __init__(self, tab):
        """Initialize FileRenamer"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Setup UI components"""
        Label(self.tab, text="File Renamer", font=(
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

        # New filename prefix
        Label(self.tab, text="New filename prefix:").pack(pady=5)
        self.new_prefix = StringVar()
        Entry(self.tab, textvariable=self.new_prefix, width=50).pack(pady=5)

        # Progress display
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.rename_files,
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

    def rename_files(self):
        """Rename matching image and label files"""
        image_dir = self.image_folder.get()
        label_dir = self.label_folder.get()
        new_prefix = self.new_prefix.get()

        if not image_dir or not label_dir or not new_prefix:
            messagebox.showerror("Error", "Please fill in all fields")
            return

        try:
            # Get all files in both directories
            image_files = set(f for f in os.listdir(
                image_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')))
            label_files = set(f for f in os.listdir(label_dir)
                              if f.lower().endswith(('.txt', '.json')))

            # Find matching pairs
            renamed_count = 0
            for i, image_file in enumerate(image_files, 1):
                # Remove extension to find matching label
                base_name = os.path.splitext(image_file)[0]
                label_types = ['.txt', '.json']
                found_label = False

                # Check both .txt and .json
                for label_type in label_types:
                    label_file = f"{base_name}{label_type}"
                    if label_file in label_files:
                        found_label = True
                        break

                if found_label:
                    # Create new names
                    new_image_name = f"{new_prefix}_{i:04d}{os.path.splitext(image_file)[1]}"
                    new_label_name = f"{new_prefix}_{i:04d}{label_type}"

                    # Rename image file
                    old_image_path = os.path.join(image_dir, image_file)
                    new_image_path = os.path.join(image_dir, new_image_name)
                    os.rename(old_image_path, new_image_path)

                    # Rename label file
                    old_label_path = os.path.join(label_dir, label_file)
                    new_label_path = os.path.join(label_dir, new_label_name)
                    os.rename(old_label_path, new_label_path)

                    renamed_count += 1
                    self.progress_text.insert(
                        'end', f"Renamed files: {renamed_count}\n")
                    self.progress_text.insert(
                        'end', f"Renamed pair:\n")
                    self.progress_text.insert(
                        'end', f"{label_file} -> {new_label_name}\n")

            if renamed_count > 0:
                messagebox.showinfo(
                    "Success", f"Successfully renamed {renamed_count} pairs")
            else:
                messagebox.showinfo(
                    "Info", "No matching image-label pairs found")

        except Exception as e:
            messagebox.showerror("Error", f"Error renaming files: {str(e)}")
