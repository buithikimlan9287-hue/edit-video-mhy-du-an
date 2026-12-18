"""Clone the user's voice from several reference clips so they can pick the best one.

Usage: python clone_test.py <out_subdir> <denoise:0|1>
"""
import sys
import time
from pathlib import Path

from vieneu import Vieneu

out_sub = sys.argv[1] if len(sys.argv) > 1 else "clone_test"
denoise = (sys.argv[2] != "0") if len(sys.argv) > 2 else True

voice_dir = Path(r"D:\Edit video MHY\giong_toi")
out_dir = Path(r"D:\Edit video MHY\output") / out_sub
out_dir.mkdir(parents=True, exist_ok=True)

text = (
    "Chào mọi người, hôm nay mình sẽ chia sẻ cách xây dựng thương hiệu cá nhân trên TikTok. "
    "Chỉ cần kiên trì đăng bài mỗi ngày, bạn sẽ thấy khách hàng tự tìm đến mình."
)

vieneu = Vieneu(backend="onnx")
refs = sorted(voice_dir.glob("mau_*.wav"))
for ref in refs:
    start = time.time()
    audio = vieneu.infer(text, ref_audio=str(ref), denoise=denoise)
    out = out_dir / f"nhanban_{ref.stem}.wav"
    vieneu.save(audio, str(out))
    print(f"{out.name}: {time.time() - start:.1f}s", flush=True)
