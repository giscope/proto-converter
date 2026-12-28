import os
import sys

import pytest

if os.environ.get("BORG_PLUGINS"):
    # borg_tests takes BORG_REPORT out of the environment when imported.
    report = os.environ.get("BORG_REPORT")
    sys.path.append(os.environ["BORG_PLUGINS"])
    pytest_plugins = ["borg_tests"]

    @pytest.hookimpl(wrapper=True, tryfirst=True)
    def pytest_sessionfinish(session):
        # Let Borg write its rows and pytest print the failures first.
        yield
        if session.shouldfail or session.shouldstop:
            return
        if session.exitstatus not in (pytest.ExitCode.OK, pytest.ExitCode.TESTS_FAILED):
            return
        print("borg-can: only")
        if report:
            with open(report, "a", encoding="utf-8") as out:
                out.write('{"end": true}\n')
