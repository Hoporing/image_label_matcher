# UI
from tkinter import Tk, ttk

# Import features
from features.polygon_finder import PolygonFinder
from features.box_remover import BoxRemover
from features.classification_modifier import ClassificationModifier
from features.image_finder import ImageFinder
from features.video_splitter import VideoSplitter
from features.image_collector import ImageCollector
from features.label_matcher import LabelMatcher
from features.label_converter import LabelConverter
from features.file_mover import FileMover
from features.file_renamer import FileRenamer
from features.dataset_processor import DatasetProcessor
from features.image_resizer import ImageResizer


class AnnotationFeatures:
    def __init__(self):
        """Initialize the main application window"""
        self.window = Tk()
        self.window.title("Annotation Features")
        self.window.geometry("1280x720")

        # Create tab control
        self.tab_control = ttk.Notebook(self.window)

        # Polygon Finder tab
        self.tab1 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab1, text="Polygon Finder")
        self.polygon_finder = PolygonFinder(self.tab1)

        # Box Remover tab
        self.tab2 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab2, text="Box Remover")
        self.box_remover = BoxRemover(self.tab2)

        # Classification Modifier tab
        self.tab3 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab3, text="Classification Modifier")
        self.classification_modifier = ClassificationModifier(self.tab3)

        # Image Finder tab
        self.tab4 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab4, text="Image Finder")
        self.image_finder = ImageFinder(self.tab4)

        # Video Splitter tab
        self.tab5 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab5, text="Video Splitter")
        self.video_splitter = VideoSplitter(self.tab5)

        # Image Collector tab
        self.tab6 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab6, text="Image Collector")
        self.image_collector = ImageCollector(self.tab6)

        # Label Matcher tab
        self.tab7 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab7, text="Label Matcher")
        self.label_matcher = LabelMatcher(self.tab7)

        # Label Converter tab
        self.tab8 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab8, text="Label Converter")
        self.label_converter = LabelConverter(self.tab8)

        # File Mover tab
        self.tab9 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab9, text="File Mover")
        self.file_mover = FileMover(self.tab9)

        # File Renamer tab
        self.tab10 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab10, text="File Renamer")
        self.file_renamer = FileRenamer(self.tab10)

        # Dataset Processor tab
        self.tab11 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab11, text="Dataset Processor")
        self.dataset_processor = DatasetProcessor(self.tab11)

        # Image Resizer tab
        self.tab12 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab12, text="Image Resizer")
        self.image_resizer = ImageResizer(self.tab12)

        self.tab_control.pack(expand=1, fill="both")


if __name__ == "__main__":
    app = AnnotationFeatures()
    app.window.mainloop()
