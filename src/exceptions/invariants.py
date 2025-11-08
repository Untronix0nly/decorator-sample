class InvariantErrorException(Exception):
    ...


class InvariantFileNotFoundError(InvariantErrorException, FileNotFoundError):
    ...


class InvariantPermissionError(InvariantErrorException, PermissionError):
    ...