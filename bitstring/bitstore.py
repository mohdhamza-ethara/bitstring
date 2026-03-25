from __future__ import annotations
import bitarray
from bitstring.exceptions import CreationError
from typing import Union, Iterable, Optional, overload, Iterator, Any

def offset_slice_indices_lsb0(key: slice, length: int) -> slice:
    pass

def offset_start_stop_lsb0(start: Optional[int], stop: Optional[int], length: int) -> tuple[int, int]:
    pass

class BitStore:
    """A light wrapper around bitarray that does the LSB0 stuff"""
    __slots__ = ('_bitarray', 'modified_length', 'immutable')

    def __init__(self, initializer: Union[int, bitarray.bitarray, str, None]=None, immutable: bool=False) -> None:
        self._bitarray = bitarray.bitarray(initializer)
        self.immutable = immutable
        self.modified_length = None

    @classmethod
    def frombytes(cls, b: Union[bytes, bytearray, memoryview], /) -> BitStore:
        pass

    @classmethod
    def frombuffer(cls, buffer, /, length: Optional[int]=None) -> BitStore:
        pass

    def setall(self, value: int, /) -> None:
        pass

    def tobytes(self) -> bytes:
        pass

    def slice_to_uint(self, start: Optional[int]=None, end: Optional[int]=None) -> int:
        pass

    def slice_to_int(self, start: Optional[int]=None, end: Optional[int]=None) -> int:
        pass

    def slice_to_hex(self, start: Optional[int]=None, end: Optional[int]=None) -> str:
        pass

    def slice_to_bin(self, start: Optional[int]=None, end: Optional[int]=None) -> str:
        pass

    def slice_to_oct(self, start: Optional[int]=None, end: Optional[int]=None) -> str:
        pass

    def __iadd__(self, other: BitStore, /) -> BitStore:
        self._bitarray += other._bitarray
        return self

    def __add__(self, other: BitStore, /) -> BitStore:
        bs = self._copy()
        bs += other
        return bs

    def __eq__(self, other: Any, /) -> bool:
        return self._bitarray == other._bitarray

    def __and__(self, other: BitStore, /) -> BitStore:
        return BitStore(self._bitarray & other._bitarray)

    def __or__(self, other: BitStore, /) -> BitStore:
        return BitStore(self._bitarray | other._bitarray)

    def __xor__(self, other: BitStore, /) -> BitStore:
        return BitStore(self._bitarray ^ other._bitarray)

    def __iand__(self, other: BitStore, /) -> BitStore:
        self._bitarray &= other._bitarray
        return self

    def __ior__(self, other: BitStore, /) -> BitStore:
        self._bitarray |= other._bitarray
        return self

    def __ixor__(self, other: BitStore, /) -> BitStore:
        self._bitarray ^= other._bitarray
        return self

    def find(self, bs: BitStore, start: int, end: int, bytealigned: bool=False) -> int:
        pass

    def rfind(self, bs: BitStore, start: int, end: int, bytealigned: bool=False):
        pass

    def findall_msb0(self, bs: BitStore, start: int, end: int, bytealigned: bool=False) -> Iterator[int]:
        pass

    def rfindall_msb0(self, bs: BitStore, start: int, end: int, bytealigned: bool=False) -> Iterator[int]:
        pass

    def count(self, value, /) -> int:
        pass

    def clear(self) -> None:
        pass

    def reverse(self) -> None:
        pass

    def __iter__(self) -> Iterable[bool]:
        for i in range(len(self)):
            yield self.getindex(i)

    def _copy(self) -> BitStore:
        """Always creates a copy, even if instance is immutable."""
        pass

    def copy(self) -> BitStore:
        pass

    def __getitem__(self, item: Union[int, slice], /) -> Union[int, BitStore]:
        raise NotImplementedError

    def getindex_msb0(self, index: int, /) -> bool:
        pass

    def getslice_withstep_msb0(self, key: slice, /) -> BitStore:
        pass

    def getslice_withstep_lsb0(self, key: slice, /) -> BitStore:
        pass

    def getslice_msb0(self, start: Optional[int], stop: Optional[int], /) -> BitStore:
        pass

    def getslice_lsb0(self, start: Optional[int], stop: Optional[int], /) -> BitStore:
        pass

    def getindex_lsb0(self, index: int, /) -> bool:
        pass

    @overload
    def setitem_lsb0(self, key: int, value: int, /) -> None:
        pass

    @overload
    def setitem_lsb0(self, key: slice, value: BitStore, /) -> None:
        pass

    def setitem_lsb0(self, key: Union[int, slice], value: Union[int, BitStore], /) -> None:
        pass

    def delitem_lsb0(self, key: Union[int, slice], /) -> None:
        pass

    def invert_msb0(self, index: Optional[int]=None, /) -> None:
        pass

    def invert_lsb0(self, index: Optional[int]=None, /) -> None:
        pass

    def any_set(self) -> bool:
        pass

    def all_set(self) -> bool:
        pass

    def __len__(self) -> int:
        return self.modified_length if self.modified_length is not None else len(self._bitarray)

    def setitem_msb0(self, key, value, /):
        pass

    def delitem_msb0(self, key, /):
        pass