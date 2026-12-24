# Copyright (C) 2026 Toit language
# Use of this source code is governed by an MIT-style license that can be
# found in the LICENSE file.

"""Check that the given Windows executables contain a signature.

Works on all platforms, but doesn't check whether the signature is valid.
"""

import struct
import sys


def is_signed(path):
    with open(path, "rb") as file:
        data = file.read()
    optional_header = struct.unpack_from("<I", data, 0x3C)[0] + 24
    is_64_bit = struct.unpack_from("<H", data, optional_header)[0] == 0x20B
    directories = optional_header + (112 if is_64_bit else 96)
    # Entry 4 is the certificate table: its offset in the file and its size.
    offset, size = struct.unpack_from("<II", data, directories + 4 * 8)
    return size > 0 and offset + size <= len(data)


unsigned = [path for path in sys.argv[1:] if not is_signed(path)]
for path in unsigned:
    print(f"Not signed: {path}")
sys.exit(1 if unsigned or len(sys.argv) < 2 else 0)
