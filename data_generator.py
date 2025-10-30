import zlib
from pathlib import Path

# Read input
data = Path("data.txt").read_bytes()

# Raw DEFLATE compressor (matches Rust DeflateEncoder)
c = zlib.compressobj(
    level=1,        # Compression::fast()
    wbits=-15       # raw deflate (no zlib headers)
)

compressed = c.compress(data)
compressed += c.flush(zlib.Z_FINISH)  # REQUIRED to finish stream

Path("data.deflate").write_bytes(compressed)
print(f"✅ Wrote raw deflate stream ({len(compressed)} bytes) to data.deflate")

# ---- Verification step ----
try:
    decompressed = zlib.decompress(compressed, wbits=-15)
    if decompressed == data:
        print("✅ Verified: decompress matches original input")
    else:
        print("❌ Decompressed output does not match input!")
except Exception as e:
    print("❌ ERROR: stream did not decompress:", e)
