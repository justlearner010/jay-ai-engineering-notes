def test_lifecycle_reports_setup_call_and_teardown(pytester):
    pytester.makeconftest(
        """
        events = []

        def pytest_sessionstart(session):
            events.append("sessionstart")

        def pytest_collection_finish(session):
            events.append(f"collection_finish:{len(session.items)}")

        def pytest_runtest_logreport(report):
            events.append(f"report:{report.when}:{report.outcome}")

        def pytest_sessionfinish(session, exitstatus):
            events.append(f"sessionfinish:{int(exitstatus)}")
            (session.config.rootpath / "events.txt").write_text(
                "\\n".join(events), encoding="utf-8"
            )
        """
    )
    pytester.makepyfile(
        """
        def test_example():
            assert 1 + 1 == 2
        """
    )

    result = pytester.runpytest("-q")

    result.assert_outcomes(passed=1)
    assert (pytester.path / "events.txt").read_text(encoding="utf-8").splitlines() == [
        "sessionstart",
        "collection_finish:1",
        "report:setup:passed",
        "report:call:passed",
        "report:teardown:passed",
        "sessionfinish:0",
    ]
