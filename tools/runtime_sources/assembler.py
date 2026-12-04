#20261203_kpopmodder: Preserve the donor assembly signature and ordered byte-concatenation behavior.
"""Preserve every input byte; no formatting, parsing, or output writes."""

from .manifest import load_manifest


def assemble(root, manifest_path):
    specifications, count = load_manifest(root, manifest_path)
    outputs = [(spec.name, spec.path, b''.join(part.read_bytes() for part in spec.parts))
               for spec in specifications]
    return outputs, count
