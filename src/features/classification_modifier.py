import os
import json
import shutil
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class ClassificationModifier:
    def __init__(self, tab):
        """Initialize the ClassificationModifier"""
        self.tab = tab
        self.progress_text = Text(self.tab, height=5, width=50)
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Classification Modifier",
              font=('Arial', 12, 'bold')).pack(pady=10)

        # Input folder path
        Label(self.tab, text="Input folder path:").pack(pady=5)
        self.input_folder = StringVar()
        Entry(self.tab, textvariable=self.input_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_input_folder).pack(pady=5)

        # Output folder path
        Label(self.tab, text="Output folder path:").pack(pady=5)
        self.output_folder = StringVar()
        Entry(self.tab, textvariable=self.output_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Classification value settings
        frame_fire = ttk.Frame(self.tab)
        frame_fire.pack(pady=5)

        Label(frame_fire, text="04 →").pack(side='left', padx=5)
        self.class_fire = StringVar(value="0")
        Entry(frame_fire, textvariable=self.class_fire,
              width=5).pack(side='left', padx=5)

        frame_smoke = ttk.Frame(self.tab)
        frame_smoke.pack(pady=10)

        Label(frame_smoke, text="01, 02, 03 →").pack(side='left', padx=5)
        self.class_smoke = StringVar(value="1")
        Entry(frame_smoke, textvariable=self.class_smoke,
              width=5).pack(side='left', padx=5)

        # Progress bar area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.modify_classification,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_input_folder(self):
        """Select source folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.input_folder.set(folder)

    def create_result_folder(self):
        """Create destination folder"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "modify_classification"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            self.output_folder.set(result_folder)

    def modify_classification(self):
        """Modify middle classification values"""
        input_folder = self.input_folder.get()
        output_folder = self.output_folder.get()
        cls_fire = self.class_fire.get()
        cls_smoke = self.class_smoke.get()

        fire_qty = 0
        smoke_qty = 0

        if not input_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select input folder")
            return

        if not output_folder:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Select output folder")
            return

        if not cls_fire or not cls_smoke:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert('end', "Error: Set classification value")
            return

        json_files = [f for f in os.listdir(
            input_folder) if f.endswith('.json')]
        total_files = len(json_files)
        processed = 0

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Processing...\nTotal files: {total_files}")

        for file_name in json_files:
            try:
                file_path = os.path.join(input_folder, file_name)
                with open(file_path, 'r', encoding='utf-8-sig') as f:
                    data = json.load(f)

                # Modify annotation
                for ann in data['annotations']:
                    value = str(ann.get('class', ''))
                    if value in ["01", "02", "03"]:
                        ann['class'] = cls_smoke
                        smoke_qty += 1
                    elif value == "04":
                        ann['class'] = cls_fire
                        fire_qty += 1

                # Create output folder if it doesn't exist
                if not os.path.exists(output_folder):
                    os.makedirs(output_folder)

                # Get relative path from input folder
                relative_path = os.path.relpath(file_path, input_folder)
                output_path = os.path.join(output_folder, relative_path)

                # Create subdirectories if needed
                os.makedirs(os.path.dirname(output_path), exist_ok=True)

                # Save to output folder
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)

                processed += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files}\n"
                                          f"Processed: {processed}")
                self.tab.update_idletasks()

            except Exception as e:
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Error processing {file_path}: {str(e)}")
                self.tab.update_idletasks()

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Complete!\n"
                                  f"Total: {total_files} EA\n"
                                  f"Processed: {processed} EA\n"
                                  f"Fire quantity: {fire_qty} EA\n"
                                  f"Smoke quantity: {smoke_qty} EA")
        self.tab.update_idletasks()

        messagebox.showinfo("Complete",
                            f"Complete to process!\n"
                            f"Total: {total_files} EA\n"
                            f"Success: {processed} EA")
