import os
import cv2
import json
import numpy as np
from tkinter import Label, Entry, Button, StringVar, Text, ttk, filedialog, messagebox


class DatasetProcessor:
    def __init__(self, tab):
        """Initialize DatasetProcessor"""
        self.tab = tab
        self.setup_ui()

    def setup_ui(self):
        """Setup UI components"""
        Label(self.tab, text="Dataset Processor",
              font=('Arial', 12, 'bold')).pack(pady=10)

        # Image folder path
        Label(self.tab, text="Image folder path:").pack(pady=5)
        self.image_dir = StringVar()
        Entry(self.tab, textvariable=self.image_dir, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_image_dir).pack(pady=5)

        # Label folder path
        Label(self.tab, text="Label folder path:").pack(pady=5)
        self.label_dir = StringVar()
        Entry(self.tab, textvariable=self.label_dir, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_label_dir).pack(pady=5)

        # Output folder path
        Label(self.tab, text="Output folder path:").pack(pady=5)
        self.output_dir = StringVar()
        Entry(self.tab, textvariable=self.output_dir, width=50).pack(pady=5)
        Button(self.tab, text="Select folder",
               command=self.select_output_dir).pack(pady=5)

        # Progress display
        self.progress_text = Text(self.tab, height=5, width=50)
        self.progress_text.pack(pady=10)

        # Process button
        self.start_button = Button(self.tab, text="Process", command=self.process_dataset,
                                   bg='#4CAF50', fg='white', font=('Arial', 10, 'bold'))
        self.start_button.pack(pady=20)

    def select_image_dir(self):
        """Select image folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.image_dir.set(folder)

    def select_label_dir(self):
        """Select label folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.label_dir.set(folder)

    def select_output_dir(self):
        """Select output folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.output_dir.set(folder)

    def polygon_to_obb(points):
        """Convert polygon coordinates to OBB (oriented bounding box)"""
        poly = np.array(points, dtype=np.float32)
        rect = cv2.minAreaRect(poly)
        box = cv2.boxPoints(rect)

        # Sort points in clockwise order
        center = np.mean(box, axis=0)
        angles = np.arctan2(box[:, 1] - center[1], box[:, 0] - center[0])
        sorted_indices = np.argsort(angles)
        box = box[sorted_indices].tolist()

        return box

    def normalize_points(points, image_size=(640, 640)):
        """Normalize coordinates to image size"""
        w, h = image_size
        normalized = [(x / w, y / h) for x, y in points]
        return normalized

    def resize_and_scale_points(points, original_size, target_size=(640, 640)):
        """Scale coordinates when resizing from original image to target size"""
        oh, ow = original_size
        th, tw = target_size

        scaled_points = []
        for x, y in points:
            scaled_x = x * (tw / ow)
            scaled_y = y * (th / oh)
            scaled_points.append((scaled_x, scaled_y))

        return scaled_points

    def process_image_and_label(self, image_path, label_path, output_image_dir, output_label_dir):
        """Process image resizing and label conversion"""
        # Load and resize image
        img = cv2.imread(image_path)
        if img is None:
            messagebox.showerror(
                "Error", f"Failed to load image: {image_path}")
            return False

        h_orig, w_orig = img.shape[:2]
        img_resized = cv2.resize(img, (640, 640))

        # Save image
        output_image_path = os.path.join(
            output_image_dir, os.path.basename(image_path))
        cv2.imwrite(output_image_path, img_resized)

        # Process label
        try:
            with open(label_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            label_lines = []

            # Extract polygon coordinates
            for annotation in data['annotations']:
                # Class number
                cls = annotation['class']
        except FileNotFoundError:
            messagebox.showerror(
                "Error", f"Label file not found: {label_path}")
            return None
        except json.JSONDecodeError:
            messagebox.showerror(
                "Error", f"Invalid JSON format in label file: {label_path}")
            return None
        except KeyError as e:
            messagebox.showerror("Error", f"Missing key in annotation: {e}")
            return None

        # Extract polygon coordinates
        for annotation in data['annotations']:
            # Class number
            cls = annotation['class']

            poly_points = annotation['polygon']

            try:
                points = [(point[0], point[1]) for point in poly_points]
                if not points:
                    self.progress_text.insert(
                        'warning', f"Polygon data in {os.path.basename(image_path)} is invalid. Skipping...")
                    continue
            except IndexError:
                self.progress_text.insert(
                    'end', f"Polygon data in {os.path.basename(image_path)} is invalid. Skipping...")
                continue

            # 1. Scale coordinates for resizing
            resized_points = DatasetProcessor.resize_and_scale_points(
                points, (h_orig, w_orig))

            # 2. Convert to OBB
            obb = DatasetProcessor.polygon_to_obb(resized_points)

            # 3. Normalize coordinates
            norm_obb = DatasetProcessor.normalize_points(obb)

            # 4. Save in YOLO format
            flat_coords = [f"{x:.12f} {y:.12f}" for x, y in norm_obb]
            label_line = f"{cls} {' '.join(flat_coords)}\n"
            label_lines.append(label_line)

        # Save label
        output_label_path = os.path.join(output_label_dir, os.path.splitext(
            os.path.basename(image_path))[0] + '.txt')
        with open(output_label_path, 'w', encoding='utf-8') as f:
            f.writelines(label_lines)

        return True

    def process_dataset(self):
        # Create output directories
        output_image_dir = os.path.join(self.output_dir.get(), "images")
        output_label_dir = os.path.join(self.output_dir.get(), "labels")
        os.makedirs(output_image_dir, exist_ok=True)
        os.makedirs(output_label_dir, exist_ok=True)

        # Get image file list
        image_files = [f for f in os.listdir(self.image_dir.get()) if f.lower().endswith(
            ('.png', '.jpg', '.jpeg', '.bmp', '.tiff'))]

        # Create progress bar
        progress = ttk.Progressbar(self.tab, length=300, mode='determinate')
        progress.pack(pady=10)
        progress['maximum'] = len(image_files)

        # Process each image and label
        for idx, image_file in enumerate(image_files):
            image_path = os.path.join(self.image_dir.get(), image_file)
            label_file = os.path.splitext(image_file)[0] + '.json'
            label_path = os.path.join(self.label_dir.get(), label_file)

            if not os.path.exists(label_path):
                messagebox.showerror(
                    "Error", f"Label file not found: {label_file}")
                continue

            self.progress_text.insert('end', f"Processing: {image_file}\n")
            if not self.process_image_and_label(image_path, label_path, output_image_dir, output_label_dir):
                messagebox.showerror(
                    "Error", f"Processing failed: {image_file}")

            # Update progress
            progress['value'] = idx + 1
            progress.update()

        messagebox.showinfo("Success", "Processing complete!")
