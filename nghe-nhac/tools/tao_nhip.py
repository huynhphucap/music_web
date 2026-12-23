"""Tính sẵn sóng nhạc cho từng bài: 8 dải tần, 12 khung mỗi giây, mỗi giá trị một byte -> public/nhip/<id>.bin
Chạy: python3 tools/tao_nhip.py   (cần numpy, ffmpeg)"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1] / "public"
RATE, FPS, SIZE = 16000, 12, 2048
EDGES = [40, 120, 220, 380, 640, 1100, 1900, 3400, 7500]


def make(mp3):
	raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
	x = np.pad(np.frombuffer(raw, "<f4"), SIZE // 2)
	at = (np.arange(int((len(x) - SIZE) / RATE * FPS)) * RATE / FPS).astype(int)
	spec = np.abs(np.fft.rfft(x[at[:, None] + np.arange(SIZE)] * np.hanning(SIZE), axis=1))
	hz = np.fft.rfftfreq(SIZE, 1 / RATE)
	bands = np.stack([spec[:, (hz >= a) & (hz < b)].mean(1) for a, b in zip(EDGES, EDGES[1:])], 1)
	top = np.maximum(np.percentile(bands, 99, axis=0), bands.max() * .01)
	out = (np.clip(bands / top, 0, 1) ** 1.15 * 255).astype(np.uint8)
	(ROOT / "nhip" / f"{mp3.stem}.bin").write_bytes(out.tobytes())
	return len(out) / FPS


(ROOT / "nhip").mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as pool:
	secs = list(pool.map(make, sorted((ROOT / "nhac").glob("*.mp3"))))
print(len(secs), "bài,", round(min(secs)), "đến", round(max(secs)), "giây")
