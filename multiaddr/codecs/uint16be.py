from typing import Any

from ..codecs import CodecBase

SIZE = 16
IS_PATH = False


class Codec(CodecBase):
    SIZE = SIZE
    IS_PATH = IS_PATH

    def to_bytes(self, proto: Any, string: str) -> bytes:
        # Match go-multiaddr's `strconv.ParseUint(s, 10, 16)`, which only
        # accepts a non-empty run of ASCII decimal digits. Python's `int()`
        # is more permissive: it also accepts a leading "+", surrounding
        # whitespace, "_" digit grouping (e.g. "80_80" -> 8080) and non-ASCII
        # decimal digits, silently coercing invalid port strings instead of
        # rejecting them (which also breaks the string<->bytes round trip).
        if not (string.isascii() and string.isdigit()):
            raise ValueError("invalid base 10 integer")
        n = int(string, 10)
        if n < 0 or n >= 65536:
            raise ValueError("integer not in range [0, 65536)")
        return n.to_bytes(2, byteorder="big")

    def to_string(self, proto: Any, buf: bytes) -> str:
        if len(buf) != 2:
            raise ValueError("buffer length must be 2 bytes")
        return str(int.from_bytes(buf, byteorder="big"))
