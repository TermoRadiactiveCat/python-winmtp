import os
import ctypes
from ctypes import wintypes
from typing import Dict, List


class Storages:
    def __init__(self) -> None:
        pass

    @classmethod
    def storages(cls) -> Dict[str, List[str]]:
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel32.GetLogicalDriveStringsW.restype = wintypes.DWORD
        kernel32.GetLogicalDriveStringsW.argtypes = [wintypes.DWORD, wintypes.LPWSTR]
        kernel32.GetDriveTypeW.restype = wintypes.UINT
        kernel32.GetDriveTypeW.argtypes = [wintypes.LPWSTR]

        DRIVE_TYPES = {
            0: 'UNKNOWN', 1: 'NO_ROOT_DIR', 2: 'REMOVABLE', 3: 'FIXED', 
            4: 'REMOTE', 5: 'CDROM', 6: 'RAMDISK',
        }

        buf = ctypes.create_unicode_buffer(256)
        n = kernel32.GetLogicalDriveStringsW(256, buf)
        return {
            'types': [
                DRIVE_TYPES.get(kernel32.GetDriveTypeW(s), '?') 
                for s in buf[:n].split('\0') if os.path.exists(s)
            ], 
            'storages': [s for s in buf[:n].split('\0') if os.path.exists(s)]
        }