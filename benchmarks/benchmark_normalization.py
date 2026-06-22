from time import perf_counter

from hangul_voice_kit import normalize_text

sample = " 안녕하세요 ?  반갑습니다 ! " * 1000
start = perf_counter()
for _ in range(1000):
    normalize_text(sample)
print(f"elapsed={perf_counter() - start:.3f}s")
