from devtoolkit.directory import analyze_directory, find_duplicate_files


def test_analyze_directory_counts_files_and_extensions(tmp_path):
    (tmp_path / "one.txt").write_text("abc", encoding="utf-8")
    (tmp_path / "two.TXT").write_text("hello", encoding="utf-8")
    (tmp_path / "README").write_text("x", encoding="utf-8")

    result = analyze_directory(tmp_path)

    assert result["total_files"] == 3
    assert result["total_bytes"] == 9
    assert result["extensions"] == {".txt": 2, "[no extension]": 1}


def test_analyze_directory_rejects_missing_path(tmp_path):
    missing = tmp_path / "missing"
    try:
        analyze_directory(missing)
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("expected FileNotFoundError")


def test_find_duplicate_files_groups_matching_content(tmp_path):
    first = tmp_path / "first.bin"
    second = tmp_path / "nested" / "second.bin"
    second.parent.mkdir()
    first.write_bytes(b"same data")
    second.write_bytes(b"same data")
    (tmp_path / "different.bin").write_bytes(b"other")

    groups = find_duplicate_files(tmp_path)

    assert len(groups) == 1
    assert set(groups[0]) == {first, second}


def test_find_duplicate_files_returns_empty_list(tmp_path):
    (tmp_path / "unique.txt").write_text("unique", encoding="utf-8")
    assert find_duplicate_files(tmp_path) == []
