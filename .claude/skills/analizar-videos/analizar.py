import ctypes
import glob
import os
import subprocess
import sys
from pathlib import Path

import nvidia.cublas
import nvidia.cudnn

for paquete in (nvidia.cublas, nvidia.cudnn):
    for lib in sorted(glob.glob(os.path.join(paquete.__path__[0], "lib", "*.so*"))):
        ctypes.CDLL(lib, mode=ctypes.RTLD_GLOBAL)

import numpy as np
from faster_whisper import WhisperModel

SEGUNDOS_ENTRE_FOTOGRAMAS = 3


def fotogramas(video: Path) -> Path:
    destino = Path("/tmp/analizar-videos") / video.stem
    destino.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(video),
         "-vf", f"fps=1/{SEGUNDOS_ENTRE_FOTOGRAMAS},scale=360:-2,tile=5x5", str(destino / "mosaico-%02d.jpg")],
        check=True,
    )
    return destino


def audio(video: Path) -> np.ndarray:
    crudo = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
        check=True, capture_output=True,
    ).stdout
    return np.frombuffer(crudo, np.float32)


def main() -> None:
    modelo = WhisperModel("large-v3", device="cuda", compute_type="float16")
    for ruta in sys.argv[1:]:
        video = Path(ruta)
        segmentos, info = modelo.transcribe(audio(video), vad_filter=True)
        print(f"## {video}\nidioma: {info.language}  duración: {info.duration:.0f} s")
        print(f"fotogramas cada {SEGUNDOS_ENTRE_FOTOGRAMAS} s: {fotogramas(video)}\n")
        for s in segmentos:
            print(f"[{s.start:5.1f}] {s.text.strip()}")
        print()


main()
