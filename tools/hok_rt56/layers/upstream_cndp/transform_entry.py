#20261203_kpopmodder: Preserve upstream_cndp transform entry in the legacy public namespace.
def apply_cndp(relative: str, base: bytes, donor_root: Path) -> bytes:
    """Apply the CNDP layer once; return unrelated paths byte-for-byte."""
    operation = {DECISIONS: _decisions, FOCUSES: _focuses, HISTORY: _history}.get(relative)
    return operation(base, donor_root) if operation else base


_NAMES = ("North Jeolla", "South Jeolla", "North Gyeongsang", "South Gyeongsang",
          "South Chungcheong", "North Chungcheong", "South Hwanghae", "North Hwanghae",
          "South Pyeongan", "North Pyeongan", "South Hamgyeong", "North Hamgyeong", "Gangwon")
_DESCRIPTIONS = (
    "Support the growth of Gunsan and inland centres to strengthen North Jeolla's development base.",
    "Support coastal centres, including Mokpo, to lay the foundations for South Jeolla's growth.",
    "Support industrial centres, including Pohang, to expand North Gyeongsang's development capacity.",
    "Promote development around Masan and Ulsan to support South Gyeongsang's growing towns.",
    "Support inland centres, including Jochiwon, to expand South Chungcheong's development capacity.",
    "Promote development around Cheongju to strengthen North Chungcheong's urban foundations.",
    "Expand development capacity around Haeju to support South Hwanghae's growth.",
    "Promote development around Sariwon to strengthen North Hwanghae's urban foundations.",
    "Support industrial centres, including Anju, to strengthen South Pyeongan's development base.",
    "Develop Unsan and industrial centres in the northern interior to expand North Pyeongan's development capacity.",
    "Support industrial growth around Hamhung to strengthen South Hamgyeong's development base.",
    "Support Najin and northern industrial centres to strengthen North Hamgyeong's development base.",
    "Support east-coast towns and inland resource centres to expand Gangwon's development capacity.",
)


