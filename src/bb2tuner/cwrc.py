import os
import sys
from ctypes import (CDLL, c_double, c_float, c_int8, c_int16, c_int32, c_int64,
                    c_uint8, c_uint16, c_uint32, c_uint64)


class Cwrc:
    def __init__(self) -> None:
        self.__load_library()
        self.__bind_signatures()

    def __load_library(self):
        if not sys.platform.startswith('win'):
            raise NotImplementedError

        lib_dir_path = os.path.dirname(__file__)
        lib_file_path = os.path.join(lib_dir_path, 'cwrc.dll')
        with os.add_dll_directory(lib_dir_path):
            self.__lib = CDLL(lib_file_path)

    def __bind_signatures(self):
        self.__lib.CWRC_Connect.argtypes = [c_uint16]
        self.__lib.CWRC_Connect.restype  = c_int32

        self.__lib.CWRC_Disconnect.argtypes = []
        self.__lib.CWRC_Disconnect.restype  = None

        self.__lib.CWRC_ReadMemMap.argtypes = [c_int32, c_int32]
        self.__lib.CWRC_ReadMemMap.restype  = c_int32

        self.__lib.CWRC_ReadExecute.argtypes = []
        self.__lib.CWRC_ReadExecute.restype  = c_int32

        self.__lib.CWRC_WriteMemMap.argtypes = [c_int32, c_uint8]
        self.__lib.CWRC_WriteMemMap.restype  = c_int32

        self.__lib.CWRC_WriteExecute.argtypes = []
        self.__lib.CWRC_WriteExecute.restype  = c_int32

        self.__lib.CWRC_FlashExecute.argtypes = []
        self.__lib.CWRC_FlashExecute.restype  = c_int32

        self.__lib.CWRC_InitializeExecute.argtypes = []
        self.__lib.CWRC_InitializeExecute.restype  = c_int32

        self.__lib.GetMem_SByte.argtypes = [c_uint16]
        self.__lib.GetMem_SByte.restype  = c_int8

        self.__lib.GetMem_SWord.argtypes = [c_uint16]
        self.__lib.GetMem_SWord.restype  = c_int16

        self.__lib.GetMem_SLong.argtypes = [c_uint16]
        self.__lib.GetMem_SLong.restype  = c_int32

        self.__lib.GetMem_SLongLong.argtypes = [c_uint16]
        self.__lib.GetMem_SLongLong.restype  = c_int64

        self.__lib.GetMem_UByte.argtypes = [c_uint16]
        self.__lib.GetMem_UByte.restype  = c_uint8

        self.__lib.GetMem_UWord.argtypes = [c_uint16]
        self.__lib.GetMem_UWord.restype  = c_uint16

        self.__lib.GetMem_ULong.argtypes = [c_uint16]
        self.__lib.GetMem_ULong.restype  = c_uint32

        self.__lib.GetMem_ULongLong.argtypes = [c_uint16]
        self.__lib.GetMem_ULongLong.restype  = c_uint64

        self.__lib.GetMem_Float.argtypes = [c_uint16]
        self.__lib.GetMem_Float.restype  = c_float

        self.__lib.GetMem_Double.argtypes = [c_uint16]
        self.__lib.GetMem_Double.restype  = c_double

        self.__lib.SetMem_SByte.argtypes = [c_uint16, c_int8]
        self.__lib.SetMem_SByte.restype  = c_int32

        self.__lib.SetMem_SWord.argtypes = [c_uint16, c_int16]
        self.__lib.SetMem_SWord.restype  = c_int32

        self.__lib.SetMem_SLong.argtypes = [c_uint16, c_int32]
        self.__lib.SetMem_SLong.restype  = c_int32

        self.__lib.SetMem_SLongLong.argtypes = [c_uint16, c_int64]
        self.__lib.SetMem_SLongLong.restype  = c_int32

        self.__lib.SetMem_UByte.argtypes = [c_uint16, c_uint8]
        self.__lib.SetMem_UByte.restype  = c_int32

        self.__lib.SetMem_UWord.argtypes = [c_uint16, c_uint16]
        self.__lib.SetMem_UWord.restype  = c_int32

        self.__lib.SetMem_ULong.argtypes = [c_uint16, c_uint32]
        self.__lib.SetMem_ULong.restype  = c_int32

        self.__lib.SetMem_ULongLong.argtypes = [c_uint16, c_uint64]
        self.__lib.SetMem_ULongLong.restype  = c_int32

        self.__lib.SetMem_Float.argtypes = [c_uint16, c_float]
        self.__lib.SetMem_Float.restype  = c_int32

        self.__lib.SetMem_Double.argtypes = [c_uint16, c_double]
        self.__lib.SetMem_Double.restype  = c_int32


    def connect(self, product_id) -> bool:
        return self.__lib.CWRC_Connect(c_uint16(product_id)).value == 1

    def disconnect(self) -> None:
        self.__lib.CWRC_Disconnect()


    def target_read_prepare(self, address, size) -> bool:
        return self.__lib.CWRC_ReadMemMap(c_int32(address), c_int32(size)).value == 1

    def target_read_commit(self) -> bool:
        return self.__lib.CWRC_ReadExecute().value == 1


    def target_write_prepare(self, address, data) -> bool:
        return self.__lib.CWRC_WriteMemMap(c_int32(address), c_uint8(data)).value == 1

    def target_write_commit(self) -> bool:
        return self.__lib.CWRC_WriteExecute().value == 1


    def target_save_flash(self) -> bool:
        return self.__lib.CWRC_FlashExecute().value == 1

    def target_reset_flash(self) -> bool:
        return self.__lib.CWRC_InitializeExecute().value == 1


    def host_get_int8(self, address):
        return self.__lib.GetMem_SByte(c_uint16(address)).value

    def host_get_int16(self, address):
        return self.__lib.GetMem_SWord(c_uint16(address)).value

    def host_get_int32(self, address):
        return self.__lib.GetMem_SLong(c_uint16(address)).value

    def host_get_int64(self, address):
        return self.__lib.GetMem_SLongLong(c_uint16(address)).value

    def host_get_uint8(self, address):
        return self.__lib.GetMem_UByte(c_uint16(address)).value

    def host_get_uint16(self, address):
        return self.__lib.GetMem_UWord(c_uint16(address)).value

    def host_get_uint32(self, address):
        return self.__lib.GetMem_ULong(c_uint16(address)).value

    def host_get_uint64(self, address):
        return self.__lib.GetMem_ULongLong(c_uint16(address)).value

    def host_get_float(self, address):
        return self.__lib.GetMem_Float(c_uint16(address)).value

    def host_get_double(self, address):
        return self.__lib.GetMem_Double(c_uint16(address)).value


    def host_set_int8(self, address, data) -> bool:
        return self.__lib.SetMem_SByte(c_uint16(address), c_int8(data)).value == 1

    def host_set_int16(self, address, data) -> bool:
        return self.__lib.SetMem_SWord(c_uint16(address), c_int16(data)).value == 1

    def host_set_int32(self, address, data) -> bool:
        return self.__lib.SetMem_SLong(c_uint16(address), c_int32(data)).value == 1

    def host_set_int64(self, address, data) -> bool:
        return self.__lib.SetMem_SLongLong(c_uint16(address), c_int64(data)).value == 1

    def host_set_uint8(self, address, data) -> bool:
        return self.__lib.SetMem_UByte(c_uint16(address), c_uint8(data)).value == 1

    def host_set_uint16(self, address, data) -> bool:
        return self.__lib.SetMem_UWord(c_uint16(address), c_uint16(data)).value == 1

    def host_set_uint32(self, address, data) -> bool:
        return self.__lib.SetMem_ULong(c_uint16(address), c_uint32(data)).value == 1

    def host_set_uint64(self, address, data) -> bool:
        return self.__lib.SetMem_ULongLong(c_uint16(address), c_uint64(data)).value == 1

    def host_set_float(self, address, data) -> bool:
        return self.__lib.SetMem_Float(c_uint16(address), c_float(data)).value == 1

    def host_set_double(self, address, data) -> bool:
        return self.__lib.SetMem_Double(c_uint16(address), c_double(data)).value == 1
