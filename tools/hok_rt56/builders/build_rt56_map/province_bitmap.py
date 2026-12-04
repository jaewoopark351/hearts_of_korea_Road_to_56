#20261203_kpopmodder: Preserve build_rt56_map province bitmap in the legacy public namespace.
def bmp_metadata(data: bytes) -> tuple[int, int, int, int, int]:
    if data[:2] != b"BM" or len(data) < 54:
        raise BuildError("provinces.bmp is not a supported BMP")
    pixel_offset = struct.unpack_from("<I", data, 10)[0]
    dib_size = struct.unpack_from("<I", data, 14)[0]
    width = struct.unpack_from("<i", data, 18)[0]
    height = struct.unpack_from("<i", data, 22)[0]
    planes = struct.unpack_from("<H", data, 26)[0]
    bits_per_pixel = struct.unpack_from("<H", data, 28)[0]
    compression = struct.unpack_from("<I", data, 30)[0]
    if dib_size < 40 or width <= 0 or height == 0:
        raise BuildError("unsupported BMP geometry")
    if planes != 1 or bits_per_pixel != 24 or compression != 0:
        raise BuildError(
            f"expected uncompressed 24-bit BMP, got planes={planes}, "
            f"bpp={bits_per_pixel}, compression={compression}"
        )
    row_stride = ((width * 3 + 3) // 4) * 4
    if pixel_offset + row_stride * abs(height) > len(data):
        raise BuildError("BMP pixel array exceeds file length")
    return pixel_offset, width, height, bits_per_pixel, row_stride


def build_provinces_bmp() -> tuple[bytes, Counter[int], int]:
    hok = (HOK_ROOT / "map/provinces.bmp").read_bytes()
    vanilla = (VANILLA_ROOT / "map/provinces.bmp").read_bytes()
    rt = bytearray((RT56_ROOT / "map/provinces.bmp").read_bytes())
    hok_meta = bmp_metadata(hok)
    vanilla_meta = bmp_metadata(vanilla)
    rt_meta = bmp_metadata(rt)
    if hok_meta != vanilla_meta or hok_meta != rt_meta:
        raise BuildError(
            f"BMP geometry mismatch: HOK={hok_meta}, vanilla={vanilla_meta}, RT56={rt_meta}"
        )

    definition = parse_definition((HOK_ROOT / "map/definition.csv").read_bytes())
    bgr_to_old_id = {
        bytes((definition[old][2], definition[old][1], definition[old][0])): old
        for old in PROVINCE_ID_MAP
    }
    rt_definition = parse_definition((RT56_ROOT / "map/definition.csv").read_bytes())
    allowed_bgr = {
        bytes((row[2], row[1], row[0])) for row in rt_definition.values()
    } | set(bgr_to_old_id)
    pixel_offset, width, height, _, row_stride = hok_meta
    counts: Counter[int] = Counter()
    overlay_pixels = 0
    for row in range(abs(height)):
        row_start = pixel_offset + row * row_stride
        for column in range(width):
            offset = row_start + column * 3
            colour = hok[offset : offset + 3]
            if colour != vanilla[offset : offset + 3]:
                if rt[offset : offset + 3] != vanilla[offset : offset + 3]:
                    x = column
                    top_y = abs(height) - 1 - row if height > 0 else row
                    raise BuildError(
                        f"RT56 changed inside the HOK overlay mask at x={x}, top-y={top_y}"
                    )
                if colour not in allowed_bgr:
                    raise BuildError(
                        f"HOK overlay colour {tuple(reversed(colour))} has no generated definition row"
                    )
                rt[offset : offset + 3] = colour
                overlay_pixels += 1
                old_id = bgr_to_old_id.get(colour)
                if old_id is not None:
                    counts[PROVINCE_ID_MAP[old_id]] += 1

    if set(counts) != set(PROVINCE_ID_MAP.values()):
        missing = sorted(set(PROVINCE_ID_MAP.values()) - set(counts))
        raise BuildError(f"custom provinces with no bitmap pixels: {missing}")
    if overlay_pixels != EXPECTED_OVERLAY_PIXELS:
        raise BuildError(
            f"expected {EXPECTED_OVERLAY_PIXELS} HOK overlay pixels, found {overlay_pixels}"
        )
    return bytes(rt), counts, overlay_pixels


