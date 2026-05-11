import os
import json
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox
from tqdm import tqdm


class LabelConverter:
    def __init__(self, tab):
        """Initialize the LabelConverter"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Set up UI components"""
        Label(self.tab, text="Label Converter", font=(
            'Arial', 12, 'bold')).pack(pady=10)

        # Input folder path
        Label(self.tab, text="Input folder path:").pack(pady=5)
        self.input_folder = StringVar()
        Entry(self.tab, textvariable=self.input_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_input_folder).pack(pady=5)

        # Output file path
        Label(self.tab, text="Output JSON file path:").pack(pady=5)
        self.result_folder = StringVar()
        Entry(self.tab, textvariable=self.result_folder, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.create_result_folder).pack(pady=5)

        # Progress text area
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Run button
        self.start_button = Button(self.tab, text="Run", command=self.process_files,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_input_folder(self):
        """Open a dialog to select the input folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.input_folder.set(folder)

    def create_result_folder(self):
        """Open a dialog to select output folder and create the output file path"""
        folder = filedialog.askdirectory()
        if folder:
            folder_name = "convert_labels"
            result_folder = os.path.join(folder, folder_name)
            os.makedirs(result_folder, exist_ok=True)
            file_path = os.path.join(result_folder, "annotations.json")
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write('')
                self.result_folder.set(file_path)
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Failed to create file: {str(e)}")

    def calculate_area(self, polygon):
        """Calculate area using shoelace formula"""
        if len(polygon) < 3:
            return 0
        x = [p[0] for p in polygon]
        y = [p[1] for p in polygon]
        return 0.5 * abs(sum(x[i]*y[(i+1) % len(polygon)] - x[(i+1) % len(polygon)]*y[i] for i in range(len(polygon))))

    def calculate_bbox(self, polygon):
        """Calculate bounding box: [x, y, width, height]"""
        x_coords = [p[0] for p in polygon]
        y_coords = [p[1] for p in polygon]
        x_min = min(x_coords)
        y_min = min(y_coords)
        width = max(x_coords) - x_min
        height = max(y_coords) - y_min
        return [x_min, y_min, width, height]

    def convert_to_coco(self, input_dir, output_path):
        """Convert all label files in the folder to COCO format"""
        coco = {
            "images": [],
            "annotations": [],
            "categories": []
        }

        coco["categories"] = [
            {"id": 0, "name": "fire", "supercategory": "object"},
            {"id": 1, "name": "smoke", "supercategory": "object"}
        ]

        image_id = 1
        annotation_id = 1

        files = [f for f in os.listdir(input_dir) if f.endswith('.json')]
        total_files = len(files)
        processed = 0
        error_qty = 0

        for file in files:
            path = os.path.join(input_dir, file)

            try:
                with open(path, 'r', encoding='utf-8-sig') as f:
                    data = json.load(f)

                # Add image metadata
                filename = data["image"]["filename"]
                width, height = data["image"]["resolution"]
                coco["images"].append({
                    "id": image_id,
                    "width": width,
                    "height": height,
                    "file_name": filename
                })

                # Process annotations
                for ann in data.get("annotations", []):
                    category_id = int(ann.get("class", "0"))

                    polygon = ann["polygon"]
                    segmentation = [sum(polygon, [])]  # flatten the list
                    bbox = self.calculate_bbox(polygon)
                    area = self.calculate_area(polygon)

                    coco["annotations"].append({
                        "id": annotation_id,
                        "image_id": image_id,
                        "category_id": category_id,
                        "segmentation": segmentation,
                        "bbox": bbox,
                        "area": area,
                        "iscrowd": 0
                    })

                    annotation_id += 1

                image_id += 1
                processed += 1

                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Processing...\n"
                                          f"Total: {total_files}\n"
                                          f"Processed: {processed}\n"
                                          f"Error: {error_qty}")
                self.tab.update_idletasks()

            except Exception as e:
                error_qty += 1
                self.progress_text.delete(1.0, 'end')
                self.progress_text.insert('end',
                                          f"Error processing {path}: {str(e)}")
                self.tab.update_idletasks()
                continue

        # Save merged COCO JSON
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(coco, f, ensure_ascii=False, indent=2)

        # Update progress in GUI
        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert('end',
                                  f"Complete!\n"
                                  f"Total: {total_files} EA\n"
                                  f"Processed: {processed} EA")
        self.tab.update_idletasks()

        messagebox.showinfo("Complete",
                            f"Conversion finished!\n"
                            f"Total: {total_files} EA\n"
                            f"Processed: {processed} EA")

    def process_files(self):
        """Run the conversion process"""
        input_folder = self.input_folder.get()
        output_path = self.result_folder.get()

        if not input_folder or not output_path:
            self.progress_text.delete(1.0, 'end')
            self.progress_text.insert(
                'end', "Error: Please select both input and output paths.")
            return

        self.convert_to_coco(input_folder, output_path)
