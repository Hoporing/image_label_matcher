import os
import json
import cv2
import numpy as np
import argparse
from pathlib import Path


def polygon_to_obb(points):
    """Convert polygon coordinates to OBB (oriented bounding box) with 4 points"""
    poly = np.array(points, dtype=np.float32).reshape(-1, 2)

    # Get minimum area rectangle
    rect = cv2.minAreaRect(poly)
    box = cv2.boxPoints(rect)

    # Sort points in clockwise order starting from top-left
    center = np.mean(box, axis=0)
    angles = np.arctan2(box[:, 1] - center[1], box[:, 0] - center[0])
    sorted_indices = np.argsort(angles)
    box = box[sorted_indices]

    return box


def normalize_points(points, img_width, img_height):
    """Normalize coordinates to 0-1 range"""
    normalized = []
    for x, y in points:
        normalized.append([x / img_width, y / img_height])
    return normalized


def convert_hub_to_google(annotations_json_path):
    """
    Convert Hub dataset (COCO format) to Google dataset (YOLO OBB format)
    Creates txt files in the same directory as annotations.json

    Args:
        annotations_json_path: Path to annotations.json file
    """
    # Output directory is the same as the annotations.json directory
    output_dir = os.path.dirname(annotations_json_path)

    # Load annotations.json
    print(f"Loading {annotations_json_path}...")
    with open(annotations_json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Create image_id to image info mapping
    image_dict = {}
    for img in data['images']:
        image_dict[img['id']] = {
            'file_name': img['file_name'],
            'width': img['width'],
            'height': img['height'],
            'annotations': []
        }

    # Group annotations by image_id
    print(f"Processing {len(data['annotations'])} annotations...")
    for ann in data['annotations']:
        image_id = ann['image_id']
        if image_id in image_dict:
            image_dict[image_id]['annotations'].append(ann)

    # Convert each image's annotations to YOLO OBB format
    total_images = len(image_dict)
    processed = 0

    for image_id, img_info in image_dict.items():
        file_name = img_info['file_name']
        img_width = img_info['width']
        img_height = img_info['height']

        # Create output txt file name (same as image name but with .txt extension)
        txt_name = Path(file_name).stem + '.txt'
        txt_path = os.path.join(output_dir, txt_name)

        # Convert annotations to YOLO OBB format
        lines = []
        for ann in img_info['annotations']:
            category_id = ann['category_id']
            segmentation = ann['segmentation'][0]  # Get first segmentation polygon

            # segmentation is [x1, y1, x2, y2, ...] format
            # Convert to [(x1, y1), (x2, y2), ...] format
            polygon_points = []
            for i in range(0, len(segmentation), 2):
                polygon_points.append([segmentation[i], segmentation[i+1]])

            # Convert polygon to OBB (4 points)
            obb = polygon_to_obb(polygon_points)

            # Normalize coordinates
            normalized_obb = normalize_points(obb, img_width, img_height)

            # Format: class_id x1 y1 x2 y2 x3 y3 x4 y4
            coords = []
            for x, y in normalized_obb:
                coords.append(f"{x:.16f}")
                coords.append(f"{y:.16f}")

            line = f"{category_id} {' '.join(coords)}\n"
            lines.append(line)

        # Write to txt file
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)

        processed += 1
        if processed % 100 == 0:
            print(f"Processed {processed}/{total_images} images...")

    print(f"\nConversion complete!")
    print(f"Total images: {total_images}")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Convert Hub dataset (COCO format) to Google dataset (YOLO OBB format)'
    )
    parser.add_argument(
        'folder_path',
        type=str,
        help='Path to folder containing annotations.json'
    )

    args = parser.parse_args()

    # Build path to annotations.json
    folder_path = args.folder_path
    annotations_json = os.path.join(folder_path, "annotations.json")

    # Check if annotations.json exists
    if not os.path.exists(annotations_json):
        print(f"Error: annotations.json not found in {folder_path}")
        print(f"Expected path: {annotations_json}")
        exit(1)

    # Run conversion
    print(f"Converting annotations from: {folder_path}")
    print(f"Output txt files will be created in the same folder.\n")
    convert_hub_to_google(annotations_json)
