![Banner](assets/Yunsu_Hwang_Banner.png)

# image_label_matcher

AI · Deep Learning Model Training Dataset의 Annotation File을 관리하는 GUI Tool.  
YOLO Format 기준으로 Image/Label Matching, 변환, 분류 수정 등 12가지 기능을 Tab으로 제공합니다.

---

## Demo

![Polygon Finder](assets/snap_2.png)

![Label Converter](assets/snap_1.png)

---

## Features

- **Label Matcher** — Image와 Label Folder를 Matching하여 쌍이 맞는 File만 결과 Folder로 복사
- **Polygon Finder** — Polygon Annotation이 포함된 Label File을 탐색하여 별도 Folder로 분리
- **Box Remover** — JSON Annotation에서 특정 Class의 Bounding Box를 일괄 삭제
- **Classification Modifier** — Label File의 Class 번호를 원하는 값으로 일괄 변환
- **Image Finder** — 조건에 맞는 Image File을 탐색하여 수집
- **Video Splitter** — Video File을 Frame 단위로 분할하여 Image로 저장
- **Image Collector** — 여러 Folder에 분산된 Image를 하나의 Folder로 수집
- **Label Converter** — Annotation Format 변환 (Hub Format → Google Format JSON 등)
- **File Mover** — 조건 기반으로 File을 원하는 Folder로 이동
- **File Renamer** — File Name을 규칙에 따라 일괄 변경
- **Dataset Processor** — Dataset을 Train/Validation으로 분할 등 전처리
- **Image Resizer** — Image를 지정 해상도로 일괄 Resize

---

## Tech Stack

| 항목       | 내용           |
| -------- | ------------ |
| Language | Python 3.12+ |
| UI       | Tkinter      |
| Vision   | OpenCV       |
| Progress | tqdm         |

---

## Getting Started

```bash
git clone https://github.com/Hoporing/image_label_matcher.git
cd image_label_matcher

pip install opencv-python tqdm

python src/annotation_features.py
```

---

## License

본 Project Source Code는 [MIT License](LICENSE)를 따릅니다.

사용된 Open Source Library:

| Library | License |
| ------- | ------- |
| OpenCV  | BSD-3   |
| tqdm    | MIT     |
