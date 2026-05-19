![Banner](assets/Hoporing_Banner.png)

# image_label_matcher

AI 학습 Dataset의 Annotation 파일을 관리하는 GUI Tool.  
YOLO Format 기준으로 Image/Label 매칭, 변환, 분류 수정 등 12가지 기능을 Tab으로 제공합니다.

---

## 실행 화면

![Polygon Finder](assets/snap_2.png)

![Label Converter](assets/snap_1.png)

---

## 주요 기능

- **Label Matcher** — Image 폴더와 Label 폴더를 매칭하여 쌍이 맞는 파일만 결과 폴더로 복사
- **Polygon Finder** — Polygon Annotation이 포함된 Label 파일을 탐색하여 별도 폴더로 분리
- **Box Remover** — JSON Annotation에서 특정 Class의 Bounding Box를 일괄 삭제
- **Classification Modifier** — Label 파일의 Class 번호를 원하는 값으로 일괄 변환
- **Image Finder** — 조건에 맞는 Image 파일을 탐색하여 수집
- **Video Splitter** — Video 파일을 Frame 단위로 분할하여 Image로 저장
- **Image Collector** — 여러 폴더에 분산된 Image를 하나의 폴더로 수집
- **Label Converter** — Annotation Format 변환 (Hub Format → Google Format JSON 등)
- **File Mover** — 조건 기반으로 파일을 원하는 폴더로 이동
- **File Renamer** — 파일명을 규칙에 따라 일괄 변경
- **Dataset Processor** — Dataset을 Train/Validation으로 분할 등 전처리
- **Image Resizer** — Image를 지정 해상도로 일괄 Resize

---

## 기술 스택

| 분류 | 내용 |
|------|------|
| 언어 | Python 3.12+ |
| UI | Tkinter |
| 영상처리 | OpenCV |
| 기타 | tqdm |

---

## 설치 및 실행

```bash
git clone https://github.com/Hoporing/image_label_matcher.git
cd image_label_matcher

pip install opencv-python tqdm

python src/annotation_features.py
```

---

## License

본 프로젝트 소스코드는 [MIT License](LICENSE)를 따릅니다.

사용된 오픈소스 라이브러리:

| Library | License |
|---------|---------|
| OpenCV | BSD-3 |
| tqdm | MIT |
