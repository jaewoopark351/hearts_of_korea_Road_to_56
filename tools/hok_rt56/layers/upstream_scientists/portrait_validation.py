#20261203_kpopmodder: Preserve upstream_scientists portrait validation in the legacy public namespace.
def verify_portraits(source: bytes, *, role: str = "scientist") -> None:
    previous = previous_bytes(PORTRAITS) if role == "scientist" else scientist_portraits()
    lines = ["", f"\t#20261112_kpopmodder: Assign Korean-only portraits to newly recruited male and female {role}s.",
             f"\t{role} = {{"]
    for gender in ("female", "male"):
        lines.append(f"\t\t{gender} = {{")
        lines.extend(f'\t\t\t"GFX_HOK_KOR_{role}_{gender}_{number:02}"' for number in range(1, 5))
        lines.append("\t\t}")
    lines.extend(("\t}", ""))
    if not previous.endswith(b"\r\n}") or source != previous[:-1] + "\r\n".join(lines).encode() + b"}":
        raise ValueError(f"{role} portrait extension changes the earlier pools or reviewed role list")


def verify_assets(outputs: dict[str, bytes]) -> None:
    from build_shared_overrides import block_spans
    for gfx, sprites, mipmap in ((GFX, SPRITES, 1), (OPERATIVE_GFX, OPERATIVE_SPRITES, 0)):
        text = outputs[gfx].decode("utf-8")
        found = {}
        for start, end in block_spans(text, "spriteType", top_level=False):
            block = text[start:end]
            names = re.findall(r'\bname\s*=\s*"([^"]+)"', block)
            textures = re.findall(r'\btexturefile\s*=\s*"([^"]+)"', block)
            if len(names) != 1 or len(textures) != 1 or names[0] in found:
                raise ValueError("recruitment sprite registry has an ambiguous definition")
            found[names[0]] = textures[0]
        if found != sprites:
            raise ValueError(f"recruitment sprite-to-DDS inventory drift: {gfx}")
        for name in sprites.values():
            data = outputs[name]
            if (len(data) != 131168 or data[:4] != b"DDS " or struct.unpack_from("<I", data, 4)[0] != 124
                    or struct.unpack_from("<II", data, 12) != (210, 156)
                    or struct.unpack_from("<I", data, 28)[0] != mipmap
                    or struct.unpack_from("<8I", data, 76) != (32, 65, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)):
                raise ValueError(f"recruitment DDS format drift: {name}")
            if gfx == OPERATIVE_GFX and data[131::4] != b"\xff" * (156 * 210):
                raise ValueError(f"operative portrait lost its selected opaque background: {name}")


def verify_collisions() -> None:
    sprite_pattern = re.compile(rb'\bname\s*=\s*"(GFX_HOK_KOR_(?:scientist|operative)_[^"]+)"')
    for root in (ROOT, Path(lock()["rt56_root"]), Path(lock()["vanilla_root"])):
        for path in (root / "interface").rglob("*.gfx"):
            if root == ROOT and path in (ROOT / GFX, ROOT / OPERATIVE_GFX):
                continue
            if sprite_pattern.search(path.read_bytes()):
                raise ValueError(f"scientist sprite collision: {path}")
        for path in (root / "portraits").glob("*.txt"):
            if root == ROOT and path == ROOT / PORTRAITS:
                continue
            if re.search(rb"(?m)^\s*KOR\s*=\s*\{", path.read_bytes()):
                raise ValueError(f"scientist KOR portrait registry collision: {path}")
        if root != ROOT:
            for name in PATHS:
                if (root / name).exists():
                    raise ValueError(f"scientist exact-path host collision: {root / name}")


