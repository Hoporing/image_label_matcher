import os
import cv2
import numpy as np
from tkinter import Tk, Label, Entry, Button, Text, StringVar, filedialog, messagebox


class ImageResizer:
    def __init__(self, tab):
        self.tab = tab
        self.target_size = (640, 640)  # Target resize size (height, width)

        # UI variables
        self.image_folder = StringVar()
        self.label_folder = StringVar()
        self.output_dir = StringVar()

        self.setup_ui()

    def setup_ui(self):
        Label(self.tab, text="Image and OBB Label Processing",
              font=('Arial', 14, 'bold')).pack(pady=10)

        Label(self.tab, text="Source Image Folder:").pack()
        Entry(self.tab, textvariable=self.image_folder, width=50).pack()
        Button(self.tab, text="Select Folder",
               command=self.select_image_folder).pack(pady=3)

        Label(self.tab, text="Source Label Folder:").pack()
        Entry(self.tab, textvariable=self.label_folder, width=50).pack()
        Button(self.tab, text="Select Folder",
               command=self.select_label_folder).pack(pady=3)

        Label(self.tab, text="Output Folder:").pack()
        Entry(self.tab, textvariable=self.output_dir, width=50).pack()
        Button(self.tab, text="Select Folder",
               command=self.select_output_dir).pack(pady=3)

        self.progress_text = Text(self.tab, height=10, width=70)
        self.progress_text.pack(pady=10)

        Button(self.tab, text="Run", bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'),
               command=self.run_process).pack(pady=10)

    def select_image_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.image_folder.set(folder)

    def select_label_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.label_folder.set(folder)

    def select_output_dir(self):
        """Select output folder"""
        folder = filedialog.askdirectory()
        if folder:
            self.output_dir.set(folder)

    # Convert bbox (center_x, center_y, width, height) in normalized coords to 4-point OBB (pixel coords)
    def bbox_to_obb(self, bbox, image_size):
        cx, cy, w, h = bbox
        h_img, w_img = image_size

        cx_o = cx * w_img
        cy_o = cy * h_img
        w_o = w * w_img
        h_o = h * h_img

        pts = np.array([
            [cx_o - w_o / 2, cy_o - h_o / 2],
            [cx_o + w_o / 2, cy_o - h_o / 2],
            [cx_o + w_o / 2, cy_o + h_o / 2],
            [cx_o - w_o / 2, cy_o + h_o / 2]
        ], dtype=np.float32)
        return pts

    # Process OBB points: denormalize → clip → resize → normalize → clip again
    def process_obb(self, obb_points, original_size):
        oh, ow = original_size
        th, tw = self.target_size

        # Denormalize to pixel coords
        denorm = np.array([[x * ow, y * oh]
                          for x, y in obb_points], dtype=np.float32)

        # Clip to image boundaries
        denorm[:, 0] = np.clip(denorm[:, 0], 0, ow)
        denorm[:, 1] = np.clip(denorm[:, 1], 0, oh)

        # Resize coordinates according to target size
        resized = denorm.copy()
        resized[:, 0] = resized[:, 0] * (tw / ow)
        resized[:, 1] = resized[:, 1] * (th / oh)

        # Normalize back to 0~1 range
        normalized = resized.copy()
        normalized[:, 0] = normalized[:, 0] / tw
        normalized[:, 1] = normalized[:, 1] / th

        # Clip normalized coords to [0,1]
        normalized[:, 0] = np.clip(normalized[:, 0], 0, 1)
        normalized[:, 1] = np.clip(normalized[:, 1], 0, 1)

        return normalized.tolist()

    # Resize and save image, return original size (height, width)
    def resize_image(self, image_path, output_path):
        img = cv2.imread(image_path)
        if img is None:
            raise FileNotFoundError(f"Failed to load image: {image_path}")

        original_size = img.shape[:2]  # (height, width)
        # cv2 resize uses (width, height)
        resized_img = cv2.resize(img, self.target_size[::-1])
        cv2.imwrite(output_path, resized_img)
        return original_size

    # Process one line of label: convert bbox if needed, resize and normalize OBB points
    def process_label_line(self, line, original_size):
        parts = line.strip().split()
        if len(parts) < 9:
            return None

        cls = parts[0]
        coords = [(float(parts[i]), float(parts[i + 1]))
                  for i in range(1, 9, 2)]
        coords_np = np.array(coords)

        # If coordinates go out of [0,1] range, treat as bbox and convert to OBB
        if np.any(coords_np < 0) or np.any(coords_np > 1):
            try:
                xs = coords_np[:, 0]
                ys = coords_np[:, 1]
                cx = (xs.min() + xs.max()) / 2
                cy = (ys.min() + ys.max()) / 2
                w = xs.max() - xs.min()
                h = ys.max() - ys.min()
                bbox = (cx, cy, w, h)
                obb_points = self.bbox_to_obb(bbox, original_size)
                # Normalize OBB points by original image size
                obb_points_norm = obb_points / \
                    np.array([original_size[1], original_size[0]])
                processed_coords = self.process_obb(
                    obb_points_norm, original_size)
            except Exception:
                return None
        else:
            # Valid OBB coords - process normally
            processed_coords = self.process_obb(coords, original_size)

        flat = []
        for x, y in processed_coords:
            flat.append(f"{x:.12f}")
            flat.append(f"{y:.12f}")

        return f"{cls} {' '.join(flat)}\n"

    # Process entire label file
    def process_label_file(self, label_path, output_path, original_size):
        if not os.path.exists(label_path):
            return False

        with open(label_path, 'r') as f:
            lines = f.readlines()

        processed_lines = []
        for line in lines:
            processed = self.process_label_line(line, original_size)
            if processed:
                processed_lines.append(processed)

        with open(output_path, 'w') as f:
            f.writelines(processed_lines)
        return True

    # Main processing routine called on button click
    def run_process(self):
        img_dir = self.image_folder.get()
        label_dir = self.label_folder.get()
        out_dir = self.output_dir.get()

        if not (img_dir and label_dir and out_dir):
            messagebox.showerror("Error", "Please select all folder paths!")
            return

        output_image_dir = os.path.join(out_dir, "images")
        output_label_dir = os.path.join(out_dir, "labels")
        os.makedirs(output_image_dir, exist_ok=True)
        os.makedirs(output_label_dir, exist_ok=True)

        img_files = [f for f in os.listdir(img_dir) if f.lower().endswith(
            ('.jpg', '.jpeg', '.png', '.bmp'))]
        total = len(img_files)

        self.progress_text.delete(1.0, 'end')
        self.progress_text.insert(
            'end', f"Start processing {total} images...\n")

        for idx, img_file in enumerate(img_files, 1):
            try:
                img_path = os.path.join(img_dir, img_file)
                label_file = os.path.splitext(img_file)[0] + '.txt'
                label_path = os.path.join(label_dir, label_file)

                out_img_path = os.path.join(output_image_dir, img_file)
                out_label_path = os.path.join(output_label_dir, label_file)

                original_size = self.resize_image(img_path, out_img_path)
                success = self.process_label_file(
                    label_path, out_label_path, original_size)

                if success:
                    self.progress_text.insert(
                        'end', f"[{idx}/{total}] Processed: {img_file}\n")
                else:
                    self.progress_text.insert(
                        'end', f"[{idx}/{total}] Label missing or failed: {label_file}\n")

            except Exception as e:
                self.progress_text.insert(
                    'end', f"[{idx}/{total}] Error: {img_file} - {str(e)}\n")

            self.progress_text.see('end')
            self.tab.update_idletasks()

        self.progress_text.insert('end', "Processing complete!\n")
