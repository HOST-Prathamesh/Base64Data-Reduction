import zlib
import base64

# ==============================
# FILE PATHS
# ==============================

input_file = "C:\\Users\\Prathamesh\\Documents\\Base64Conversion\\Base64Plt\\NewData.txt"
compressed_text_file = "compressed.txt"
restored_file = "restored_output.txt"

# ==============================
# STEP 1: READ ORIGINAL FILE
# ==============================

with open(input_file, "rb") as f:
    original_data = f.read()

print("Original file loaded.")

# ==============================
# STEP 2: COMPRESS
# ==============================

compressed_binary = zlib.compress(original_data, level=9)

# Convert compressed binary → Base64 text
compressed_base64 = base64.b64encode(compressed_binary)

# Save as TEXT file
with open(compressed_text_file, "wb") as f:
    f.write(compressed_base64)

print("Compressed text file saved as:", compressed_text_file)

# ==============================
# STEP 3: RESTORE FROM TEXT
# ==============================

with open(compressed_text_file, "rb") as f:
    compressed_base64_read = f.read()

# Base64 decode → compressed binary
compressed_binary_read = base64.b64decode(compressed_base64_read)

# Decompress
decompressed_data = zlib.decompress(compressed_binary_read)

# Save restored file
with open(restored_file, "wb") as f:
    f.write(decompressed_data)

print("Restored file saved as:", restored_file)

# ==============================
# SIZE COMPARISON
# ==============================

original_size = len(original_data)
compressed_size = len(compressed_base64)

reduction_percent = round((1 - compressed_size / original_size) * 100, 2)

print("\n===== SIZE REPORT =====")
print("Original Size   :", original_size, "bytes")
print("Compressed Size :", compressed_size, "bytes")
print("Reduction       :", reduction_percent, "%")

# ==============================
# VERIFY EXACT MATCH
# ==============================

if original_data == decompressed_data:
    print("\n✅ SUCCESS: Data restored EXACTLY (lossless compression)")
else:
    print("\n❌ ERROR: Data mismatch!")
