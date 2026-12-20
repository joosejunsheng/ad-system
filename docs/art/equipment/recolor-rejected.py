"""User-authorized deterministic Pine Bow material variant; preserve original alpha."""
import colorsys
import sys
import struct
import zlib
from pathlib import Path

source, destination = map(Path, sys.argv[1:3])
mode = sys.argv[3]
data = source.read_bytes()
assert data[:8] == b'\x89PNG\r\n\x1a\n'
chunks, offset = [], 8
while offset < len(data):
    length = struct.unpack('>I', data[offset:offset + 4])[0]
    kind = data[offset + 4:offset + 8]
    body = data[offset + 8:offset + 8 + length]
    assert zlib.crc32(kind + body) == struct.unpack('>I', data[offset + 8 + length:offset + 12 + length])[0]
    chunks.append((kind, body))
    offset += 12 + length
header = next(body for kind, body in chunks if kind == b'IHDR')
width, height, depth, color, compression, filtering, interlace = struct.unpack('>IIBBBBB', header)
assert (depth, color, compression, filtering, interlace) == (8, 6, 0, 0, 0)
raw = zlib.decompress(b''.join(body for kind, body in chunks if kind == b'IDAT'))
stride = width * 4
assert len(raw) == height * (stride + 1)
original = bytearray()
previous = bytearray(stride)
for y in range(height):
    start = y * (stride + 1)
    filter_type = raw[start]
    assert 0 <= filter_type <= 4
    row = bytearray(raw[start + 1:start + 1 + stride])
    for x in range(stride):
        left = row[x - 4] if x >= 4 else 0
        up = previous[x]
        upper_left = previous[x - 4] if x >= 4 else 0
        if filter_type == 1: prediction = left
        elif filter_type == 2: prediction = up
        elif filter_type == 3: prediction = (left + up) // 2
        elif filter_type == 4:
            p = left + up - upper_left
            distances = [abs(p - left), abs(p - up), abs(p - upper_left)]
            prediction = [left, up, upper_left][distances.index(min(distances))]
        else: prediction = 0
        row[x] = (row[x] + prediction) & 255
    original.extend(row)
    previous = row
pixels = bytearray()
def smooth(value):
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)

# Restrict metal recoloring to the four existing fittings. A hue-only mask also
# catches warm wood shadows, so feather both the spatial and material masks.
fittings = [(0.78, 0.06, 0.92, 0.19), (0.42, 0.31, 0.54, 0.41),
            (0.33, 0.53, 0.44, 0.63), (0.13, 0.81, 0.27, 0.96)]
for index in range(0, len(original), 4):
    red, green, blue, alpha = original[index:index + 4]
    hue, saturation, value = colorsys.rgb_to_hsv(red / 255, green / 255, blue / 255)
    if alpha:
        x, y = (index // 4 % width) / width, (index // 4 // width) / height
        region = max(smooth((x - left) / .015) * smooth((right - x) / .015)
                     * smooth((y - top) / .015) * smooth((bottom - y) / .015)
                     for left, top, right, bottom in fittings)
        weight = region * smooth((.105 - hue) / .04) * smooth(saturation / .18)
        if mode in {"silver", "glass"}:
            weight = smooth((value - .3) / .2)
            pine = (red / 255, green / 255, blue / 255)
            iron = colorsys.hsv_to_rgb(.49 if mode == "glass" else .60, .30 if mode == "glass" else .08, value)
        if mode not in {"silver", "glass"}: pine = colorsys.hsv_to_rgb(.08 if mode == "gold" else .11, saturation * (.75 if mode == "gold" else .25), value * (.85 if mode == "gold" else .92))
        if mode not in {"silver", "glass"}: iron = colorsys.hsv_to_rgb(.12 if mode == "gold" else .92, saturation * .75, value * .9)
        red, green, blue = (round((a * (1 - weight) + b * weight) * 255) for a, b in zip(pine, iron))
    pixels.extend((red, green, blue, alpha))
assert pixels[3::4] == original[3::4]
def chunk(kind, body):
    return struct.pack('>I', len(body)) + kind + body + struct.pack('>I', zlib.crc32(kind + body))
encoded = b''.join(b'\0' + pixels[y * stride:(y + 1) * stride] for y in range(height))
metadata = b''.join(chunk(kind, body) for kind, body in chunks if kind in {b'sRGB', b'iCCP', b'gAMA', b'cHRM', b'pHYs'})
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_bytes(data[:8] + chunk(b'IHDR', header) + metadata + chunk(b'IDAT', zlib.compress(encoded, 9)) + chunk(b'IEND', b''))
print(f'Saved {destination}; dimensions and alpha unchanged.')
