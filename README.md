# Privacy-Preserving Face Blurring and Anonymization Tool

A Python/OpenCV application that detects faces in images, video files, and webcam streams, then obscures detected face regions using Gaussian blur, pixelation, or solid fill.

## 1. Project structure

```text
Privacy_Preserving_Face_Anonymization/
├── main.py
├── config.yaml
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── detector.py
│   ├── filters.py
│   └── video_processor.py
├── tests/
│   └── test_filters.py
└── results/
    ├── images/
    ├── videos/
    └── benchmarks/
```

## 2. Requirements and installation

Python 3.9 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

The Haar Cascade XML classifier is provided by the installed OpenCV package through `cv2.data.haarcascades`; a separate model download is not required.

## 3. Run the application

Run commands from the project root directory.

### Process an image

```bash
python main.py --source image --input sample.jpg --output results/images/blurred.jpg
```

### Process a video with Gaussian blur

```bash
python main.py --source video --input input.mp4 --output results/videos/output.mp4 --method gaussian
```

### Process a video with pixelation

```bash
python main.py --source video --input input.mp4 --output results/videos/pixelated.mp4 --method pixelate
```

### Use the webcam

```bash
python main.py --source webcam --camera 0 --output results/videos/webcam_output.mp4
```

Press `q` in the preview window to stop webcam/video display.

### Save benchmark summary

```bash
python main.py --source video --input input.mp4 --output results/videos/output.mp4 --benchmark-json results/benchmarks/summary.json
```

Per-frame timing data is also saved beside the output video as a `.frames.csv` file.

## 4. Configuration

Edit `config.yaml` to change detection and anonymization settings.

- `scale_factor`: image pyramid step used by Haar detection.
- `min_neighbors`: higher values generally reduce false detections but may miss faces.
- `min_size`: minimum face detection dimensions.
- `method`: `gaussian`, `pixelate`, or `solid`.
- `blur_kernel`: odd Gaussian kernel size.
- `pixelation_scale`: lower values produce stronger pixelation.
- `padding`: expands the detected box before anonymization.
- `mask_shape`: `rectangle` or `ellipse`; rectangle is recommended for privacy.
- `frame_skip`: keep this at `1` to process every frame.

## 5. Evaluation and benchmarks

The application reports:

- Number of frames read and processed.
- Number of detected face instances.
- Detection, anonymization, and writing time.
- Total processing time.
- Average end-to-end FPS.

Run multiple representative videos at different resolutions (for example 720p and 1080p), with single-person and crowded scenes. Use the same hardware and settings for fair comparisons.

**Important:** FPS and detected-face counts are performance observations, not proof that every face was detected. To calculate precision, recall, and false-negative rate, annotate a test set with ground-truth face boxes and compare detections using a documented IoU threshold. The project must report missed faces and failure cases honestly.

## 6. Testing

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

Also perform manual tests using:
- Single-face images.
- Multiple faces in one image.
- Different lighting conditions.
- Partially occluded faces.
- Small/distant faces.
- 720p and 1080p videos.
- Invalid paths and unsupported files.

## 7. Limitations

- Haar Cascade is a classical frontal-face detector. It may miss profiles, heavily occluded faces, small/distant faces, or faces under difficult lighting.
- The system anonymizes detected faces only. Missed detections remain unmasked.
- Processing every frame is important for privacy; frame skipping can leave faces visible in skipped frames and is not recommended for privacy-sensitive output.
- Webcam support depends on local camera permissions and available OpenCV GUI support.
- Codec availability differs across operating systems. If MP4 writing fails, try an AVI output and a compatible codec installation.
- This project is a prototype and does not by itself establish legal compliance with GDPR or any other privacy regulation.

## 8. Dataset

The project topic specifies CelebA. Download the dataset from its official/Kaggle distribution and use it for a documented evaluation split. Do not describe another dataset as CelebA. Record the exact dataset source, subset, number of images, and any annotations used.

## 9. Team contribution mapping

- Student 1: face detection module and dataset/test-image preparation (`src/detector.py` and detection evaluation data).
- Student 2: anonymization methods (`src/filters.py`).
- Student 3: frame-by-frame video and webcam processing (`src/video_processor.py`).
- Student 4: configuration, CLI integration, testing coordination, benchmarks, repository, and README (`src/config.py`, `main.py`, `tests/`, documentation).

## 10. Academic integrity and reproducibility

The team should understand, test, and adapt the implementation. Cite external sources and libraries used. Ensure the report, presentation, benchmark files, and submitted source code show the same implementation and results.
