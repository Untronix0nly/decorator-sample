import os

import pytest
from pyfakefs.fake_filesystem import FakeFilesystem

from src.exceptions.invariants import  InvariantFileNotFoundError, InvariantPermissionError
from src.invariants import check_validity


def test_invariant_should_fail_because_non_existance(fs: FakeFilesystem):
    # Arrange
    fs.create_dir("test")
    test_pathes: list[str] = [os.path.join("test", "test")]
    # Act / Assert
    with pytest.raises(InvariantFileNotFoundError):
        check_validity(test_pathes)



def test_invariant_should_fail_because_permission(fs: FakeFilesystem):
    fs.create_dir("test")
    fs.create_file(os.path.join("test", "test"))
    fs.chmod(os.path.join("test", "test"), 0o000)
    test_pathes: list[str] = [os.path.join("test", "test")]
    with pytest.raises(InvariantPermissionError):
        check_validity(test_pathes)



def test_invariant_should_success(fs: FakeFilesystem):
    # Arrange
    fs.create_dir("test")
    fs.create_file(os.path.join("test", "test"))
    test_pathes: list[str] = [os.path.join("test", "test")]
    # Act
    paths = check_validity(test_pathes)
    #Assert
    assert len(paths) == len(test_pathes)
    assert paths == test_pathes
