from __future__ import annotations
import struct
import math
import functools
from typing import Union, Optional, Dict, Callable
import bitarray
from bitstring.bitstore import BitStore
import bitstring
from bitstring.fp8 import p4binary_fmt, p3binary_fmt
from bitstring.mxfp import e3m2mxfp_fmt, e2m3mxfp_fmt, e2m1mxfp_fmt, e4m3mxfp_saturate_fmt, e5m2mxfp_saturate_fmt, e4m3mxfp_overflow_fmt, e5m2mxfp_overflow_fmt
CACHE_SIZE = 256

def tidy_input_string(s: str) -> str:
    """Return string made lowercase and with all whitespace and underscores removed."""
    pass

@functools.lru_cache(CACHE_SIZE)
def str_to_bitstore(s: str) -> BitStore:
    pass

def bin2bitstore(binstring: str) -> BitStore:
    pass

def bin2bitstore_unsafe(binstring: str) -> BitStore:
    pass

def hex2bitstore(hexstring: str) -> BitStore:
    pass

def oct2bitstore(octstring: str) -> BitStore:
    pass

def ue2bitstore(i: Union[str, int]) -> BitStore:
    pass

def se2bitstore(i: Union[str, int]) -> BitStore:
    pass

def uie2bitstore(i: Union[str, int]) -> BitStore:
    pass

def sie2bitstore(i: Union[str, int]) -> BitStore:
    pass

def bfloat2bitstore(f: Union[str, float], big_endian: bool) -> BitStore:
    pass

def p4binary2bitstore(f: Union[str, float]) -> BitStore:
    pass

def p3binary2bitstore(f: Union[str, float]) -> BitStore:
    pass

def e4m3mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass

def e5m2mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass

def e3m2mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass

def e2m3mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass

def e2m1mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass
e8m0mxfp_allowed_values = [float(2 ** x) for x in range(-127, 128)]

def e8m0mxfp2bitstore(f: Union[str, float]) -> BitStore:
    pass

def mxint2bitstore(f: Union[str, float]) -> BitStore:
    pass

def int2bitstore(i: int, length: int, signed: bool) -> BitStore:
    pass

def intle2bitstore(i: int, length: int, signed: bool) -> BitStore:
    pass

def float2bitstore(f: Union[str, float], length: int, big_endian: bool) -> BitStore:
    pass
literal_bit_funcs: Dict[str, Callable[..., BitStore]] = {'0x': hex2bitstore, '0X': hex2bitstore, '0b': bin2bitstore, '0B': bin2bitstore, '0o': oct2bitstore, '0O': oct2bitstore}

def bitstore_from_token(name: str, token_length: Optional[int], value: Optional[str]) -> BitStore:
    pass