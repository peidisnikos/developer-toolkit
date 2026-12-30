import hashlib

import pytest

from devtoolkit.files import sha256_file


def test_sha256_file_matches_standard_library(tmp_path):
    target = tmp_path / "sample.txt"
    target.write_bytes(b"developer toolkit")
    expected = hashlib.sha256(b"developer toolkit").hexdigest()
    assert sha256_file(target) == expected


def test_sha256_file_supports_small_chunks(tmp_path):
    target = tmp_path / "sample.bin"
    target.write_bytes(b"abcdef")
    assert sha256_file(target, chunk_size=2) == hashlib.sha256(b"abcdef").hexdigest()


def test_sha256_file_rejects_invalid_chunk_size(tmp_path):
    target = tmp_path / "sample.txt"
    target.write_text("x", encoding="utf-8")
    with pytest.raises(ValueError):
        sha256_file(target, chunk_size=0)
