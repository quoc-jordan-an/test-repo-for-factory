if __name__ == "__main__":
    print("a95095d2-62dc-4f3d-9760-57e8598c3ede")
else:
    # This file shadows the stdlib token module. Re-export the real one so
    # imports such as `from token import EXACT_TOKEN_TYPES` keep working.
    import importlib.util
    import os

    _stdlib_path = os.path.join(os.path.dirname(os.__file__), "token.py")
    _spec = importlib.util.spec_from_file_location("_stdlib_token", _stdlib_path)
    if _spec is None or _spec.loader is None:
        raise ImportError("cannot load stdlib token module")
    _stdlib_token = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_stdlib_token)
    _skip = {
        "__name__",
        "__file__",
        "__loader__",
        "__package__",
        "__spec__",
        "__cached__",
        "__builtins__",
    }
    globals().update(
        {
            _name: _value
            for _name, _value in vars(_stdlib_token).items()
            if _name not in _skip
        }
    )
    del _stdlib_path, _spec, _stdlib_token, _skip, importlib, os
