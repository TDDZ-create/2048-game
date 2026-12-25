"""Generate 2048-style app icon with large "2048" text."""
import struct, zlib, math

def create_png(width, height, pixels_func):
    """Create PNG from pixel function f(x, y) -> (r, g, b, a)."""
    raw = b''
    for y in range(height):
        raw += b'\x00'  # filter byte
        for x in range(width):
            r, g, b, a = pixels_func(x, y)
            raw += struct.pack('BBBB', max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)), max(0, min(255, a)))

    def chunk(ct, d):
        c = ct + d
        return struct.pack('>I', len(d)) + c + struct.pack('>I', zlib.crc32(c) & 0xFFFFFFFF)

    ihdr = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) +
            chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))

def hex_to_rgb(h):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

# 2048 color palette
BG    = hex_to_rgb('#edc22e')  # golden yellow (2048 tile color)
BG2   = hex_to_rgb('#f0d050')  # lighter gold gradient
TEXT  = (*hex_to_rgb('#f9f6f2'), 255)  # white text
BOARD = hex_to_rgb('#bbada0')  # board brown (for border)

# Simple 5x3 font for digits (each digit is 5 wide x 9 tall relative units)
# Digits encoded as bitmaps (rows of 5 bits, top to bottom, 9 rows each)
DIGITS = {
    '2': [0b01110, 0b10001, 0b10001, 0b00001, 0b00010, 0b00100, 0b01000, 0b10000, 0b11111],
    '0': [0b01110, 0b10001, 0b10011, 0b10101, 0b11001, 0b10001, 0b10001, 0b10001, 0b01110],
    '4': [0b00010, 0b00110, 0b01010, 0b10010, 0b11111, 0b00010, 0b00010, 0b00010, 0b00010],
    '8': [0b01110, 0b10001, 0b10001, 0b01110, 0b10001, 0b10001, 0b10001, 0b10001, 0b01110],
}

def draw_char(px, x0, y0, cw, ch, char, color):
    """Draw a digit bitmap onto pixel function px."""
    bitmap = DIGITS[char]
    rows = len(bitmap)
    cols = 5
    for row in range(rows):
        bits = bitmap[row]
        for col in range(cols):
            if bits & (1 << (cols - 1 - col)):
                bx = int(x0 + col * cw / cols)
                by = int(y0 + row * ch / rows)
                ex = int(x0 + (col + 1) * cw / cols)
                ey = int(y0 + (row + 1) * ch / rows)
                for py in range(by, ey):
                    for px2 in range(bx, ex):
                        px(px2, py, color)

def make_icon(size):
    margin = size * 0.08
    usable = size - 2 * margin
    char_w = usable * 0.22
    spacing = usable * 0.04
    total_w = 4 * char_w + 3 * spacing
    start_x = (size - total_w) / 2
    char_h = usable * 0.65
    start_y = (size - char_h) / 2

    # Rounded rect background
    radius = size * 0.18
    pixels = {}

    def set_pixel(x, y, color):
        pixels[(x, y)] = color

    # Draw background rounded rect with gradient
    for y in range(size):
        for x in range(size):
            # Check if in rounded rect
            cx = x
            cy = y
            # Determine corner
            in_corner = False
            corner_dist = 0
            if x < radius and y < radius:
                dx, dy = radius - x, radius - y
                corner_dist = math.sqrt(dx*dx + dy*dy)
                in_corner = True
            elif x >= size - radius and y < radius:
                dx, dy = x - (size - radius), radius - y
                corner_dist = math.sqrt(dx*dx + dy*dy)
                in_corner = True
            elif x < radius and y >= size - radius:
                dx, dy = radius - x, y - (size - radius)
                corner_dist = math.sqrt(dx*dx + dy*dy)
                in_corner = True
            elif x >= size - radius and y >= size - radius:
                dx, dy = x - (size - radius), y - (size - radius)
                corner_dist = math.sqrt(dx*dx + dy*dy)
                in_corner = True

            if in_corner and corner_dist > radius:
                set_pixel(x, y, (0, 0, 0, 0))  # transparent corner
            else:
                # Gradient from BG to BG2 (top to bottom)
                t = y / size
                r = int(BG[0] + (BG2[0] - BG[0]) * t)
                g = int(BG[1] + (BG2[1] - BG[1]) * t)
                b = int(BG[2] + (BG2[2] - BG[2]) * t)
                set_pixel(x, y, (r, g, b, 255))

    # Draw border
    border_w = max(2, int(size * 0.025))
    for y in range(size):
        for x in range(size):
            # Simple border: if near edge but inside rect
            if (x < border_w or x >= size - border_w or
                y < border_w or y >= size - border_w):
                # Check if not in transparent corner
                if (x, y) in pixels and pixels[(x, y)][3] == 255:
                    # Darken slightly
                    r, g, b, _ = pixels[(x, y)]
                    set_pixel(x, y, (max(0, r - 40), max(0, g - 40), max(0, b - 40), 255))

    # Draw "2048" text
    chars = ['2', '0', '4', '8']
    for i, ch in enumerate(chars):
        x0 = start_x + i * (char_w + spacing)
        draw_char(set_pixel, x0, start_y, char_w, char_h, ch, TEXT)

    def get_pixel(x, y):
        if (x, y) in pixels:
            return pixels[(x, y)]
        return (0, 0, 0, 0)

    return create_png(size, size, get_pixel)

for size, name in [(192, 'icon-192.png'), (512, 'icon-512.png')]:
    png_data = make_icon(size)
    with open(f'icons/{name}', 'wb') as f:
        f.write(png_data)
    print(f'Created icons/{name} ({size}x{size}, {len(png_data)} bytes)')

print('Done!')
