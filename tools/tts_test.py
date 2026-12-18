import time
from vieneu import Vieneu

vieneu = Vieneu(backend="onnx")
print("Preset voices:", vieneu.list_preset_voices())

text = "Xin chào, đây là bản thử giọng đọc tiếng Việt bằng VieNeu chạy trên máy của bạn."
start = time.time()
audio = vieneu.infer(text)
elapsed = time.time() - start
vieneu.save(audio, r"D:\Edit video MHY\output\test_vieneu.wav")
print(f"Saved output/test_vieneu.wav in {elapsed:.1f}s")
