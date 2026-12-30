from devtoolkit.environment import get_environment_info


def test_environment_info_contains_expected_fields():
    info = get_environment_info()

    assert {
        "python_version",
        "python_implementation",
        "platform",
        "system",
        "machine",
        "executable",
    } == set(info)
    assert info["python_version"]
    assert info["executable"]
