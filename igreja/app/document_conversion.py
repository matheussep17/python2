"""Supported document conversions and the local Office backend."""

import os
import shutil
from pathlib import Path


DOCUMENT_OUTPUTS = {
    "doc": ("docx", "odt", "pdf", "txt"),
    "docx": ("doc", "odt", "pdf", "txt"),
    "odt": ("docx", "doc", "pdf", "txt"),
    "xls": ("xlsx", "ods", "pdf", "csv"),
    "xlsx": ("xls", "ods", "pdf", "csv"),
    "ods": ("xlsx", "xls", "pdf", "csv"),
    "csv": ("xlsx", "ods", "pdf"),
    "pdf": ("txt",),
}

OFFICE_FILTERS = {
    "txt": "txt:Text (encoded):UTF8",
    "csv": "csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,0",
}


def find_libreoffice():
    executable = shutil.which("soffice.com") or shutil.which("soffice")
    if executable:
        return executable
    for key in ("ProgramW6432", "ProgramFiles", "ProgramFiles(x86)"):
        directory = os.environ.get(key)
        if directory:
            candidate = Path(directory) / "LibreOffice" / "program" / "soffice.com"
            if candidate.is_file():
                return str(candidate)
    return None
