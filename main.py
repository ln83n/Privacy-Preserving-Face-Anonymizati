"""
Privacy-Preserving Face Blurring and Anonymization Tool
=======================================================

Command-line entry point for image, video, and webcam anonymization.
"""

import argparse
import json
from pathlib import Path

from src.config import load_config
from src.detector import FaceDetector
from src.video_processor import VideoProcessor, SUPPORTED_IMAGE_EXTENSIONS, SUPPORTED_VIDEO_EXTENSIONS

def build_parser():
    parser = argparse.ArgumentParser(
        description="Detect and anonymize faces in images, videos, or webcam streams."
    )
    parser.add_argument("--input", help="Input image or video path.")
    parser.add_argument("--output", help="Output image/video path.")
    parser.add_argument("--source", choices=["image", "video", "webcam"],
                        help="Input source type. Inferred from file extension when omitted.")
    parser.add_argument("--camera", type=int, default=0, help="Webcam device index.")
    parser.add_argument("--method", choices=["gaussian", "pixelate", "solid"],
                        help="Override anonymization method.")
    parser.add_argument("--config", default="config.yaml", help="YAML configuration path.")
    parser.add_argument("--display", action="store_true", help="Display processed video/webcam.")
    parser.add_argument("--benchmark-json", help="Optional path to save benchmark summary JSON.")
    return parser

def save_json(data, path):
    if not path:
        return
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(data, indent=2), encoding="utf-8")

def main():
    args = build_parser().parse_args()
    config = load_config(args.config)

    if args.method:
        config["anonymization"]["method"] = args.method

    detector_settings = config["detection"]
    detector = FaceDetector(
        scale_factor=detector_settings["scale_factor"],
        min_neighbors=detector_settings["min_neighbors"],
        min_size=detector_settings["min_size"],
        equalize_histogram=detector_settings["equalize_histogram"],
    )
    processor = VideoProcessor(detector, config)

    source = args.source
    if source is None and args.input:
        suffix = Path(args.input).suffix.lower()
        if suffix in SUPPORTED_IMAGE_EXTENSIONS:
            source = "image"
        elif suffix in SUPPORTED_VIDEO_EXTENSIONS:
            source = "video"
        else:
            raise SystemExit(
                f"Cannot infer input type from '{suffix}'. Use --source image or --source video."
            )

    if source == "webcam":
        result = processor.process_webcam(
            output_path=args.output, camera_index=args.camera, display=True
        )
    else:
        if not args.input:
            raise SystemExit("--input is required for image and video sources.")
        if not args.output:
            raise SystemExit("--output is required for image and video sources.")
        if source == "image":
            result = processor.process_image(args.input, args.output)
        elif source == "video":
            result = processor.process_video(args.input, args.output, display=args.display)
        else:
            raise SystemExit("Specify --source image, --source video, or --source webcam.")

    print("\n========== PROCESSING SUMMARY ==========")
    print(json.dumps(result, indent=2))
    save_json(result, args.benchmark_json)

if __name__ == "__main__":
    main()
