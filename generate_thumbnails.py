
import cv2
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
VIDEO_DIR = BASE_DIR / "portfolio" / "static" / "videos"
IMAGE_DIR = BASE_DIR / "portfolio" / "static" / "images"

IMAGE_DIR.mkdir(parents=True, exist_ok=True)

# Video-to-thumbnail names
videos = {
    "showreel.mp4": "showreel-thumb.jpg",
    "jccf-behind-the-scene.mp4": "jccf-thumb.jpg",
    "mangoworld.mp4": "mangoworld-thumb.jpg",
}

for video_name, image_name in videos.items():
    video_path = VIDEO_DIR / video_name
    image_path = IMAGE_DIR / image_name

    if not video_path.exists():
        print(f"Video not found: {video_name}")
        continue

    capture = cv2.VideoCapture(str(video_path))

    if not capture.isOpened():
        print(f"Could not open: {video_name}")
        continue

    # Extract a frame at approximately 25% of the video
    frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_position = max(0, int(frame_count * 0.25))

    capture.set(cv2.CAP_PROP_POS_FRAMES, frame_position)
    success, frame = capture.read()

    if success:
        cv2.imwrite(str(image_path), frame)
        print(f"Thumbnail created: {image_name}")
    else:
        print(f"Could not extract frame from: {video_name}")

    capture.release()

print("\nThumbnail generation completed.")
