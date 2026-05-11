# image_label_matcher

AI 학습 Dataset의 Annotation 파일을 관리하는 GUI Tool.  
YOLO Format 기준으로 Image/Label 매칭, 변환, 분류 수정 등 12가지 기능을 제공합니다.

---

## 실행 화면

![Demo](docs/demo.gif)
<!-- Demo GIF 또는 Screenshot 추가 후 위 경로 업데이트 -->

---

## 주요 기능 (Tab 구성)

| Tab | 기능 |
|-----|------|
| Polygon Finder | Polygon Annotation이 포함된 파일 탐색 |
| Box Remover | 특정 Class의 Bounding Box 삭제 |
| Classification Modifier | Label의 Class 번호 일괄 수정 |
| Image Finder | 조건에 맞는 Image 탐색 |
| Video Splitter | Video → Frame 분할 |
| Image Collector | 여러 폴더의 Image 수집 |
| **Label Matcher** | Image ↔ Label 파일 매칭 후 복사 |
| Label Converter | Annotation Format 변환 (Hub → Google 등) |
| File Mover | 조건 기반 파일 이동 |
| File Renamer | 파일 일괄 이름 변경 |
| Dataset Processor | Dataset 전처리 (Split 등) |
| Image Resizer | Image 일괄 Resize |

---

## 기술 스택

| 분류 | 내용 |
|------|------|
| 언어 | Python 3.12+ |
| UI | Tkinter |
| 영상처리 | OpenCV |

---

## 설치 및 실행

```bash
git clone https://github.com/Hoporing/image_label_matcher.git
cd image_label_matcher

pip install opencv-python

python src/annotation_features.py
```

---

## License

[MIT License](LICENSE)
