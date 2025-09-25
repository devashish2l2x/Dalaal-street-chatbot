"""
Minimal shim for Python 3.13+ where the stdlib module `imghdr` was removed.
Provides a stub `what` function to satisfy libraries importing `imghdr`.
"""

from typing import Optional, Union


def what(file: Union[str, bytes, object], h: Optional[bytes] = None) -> Optional[str]:
    return None

