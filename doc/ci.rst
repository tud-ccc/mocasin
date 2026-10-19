Continuous Integration
======================

Forgejo Actions is configured in .forgejo/workflows/tests.yaml.
The workflows run on pushes and can also be triggered by the core workflow
for plugin integration checks.

The test matrix covers Python 3.11 and Python 3.12. Each test job builds
wheels, installs them, checks dependencies, and runs pytest.
The formatting job runs Black on Python 3.11.

The core workflow also runs weekly and triggers tests for maps-examples,
GBM, and fivegsim. The workflow logs show the source revisions used by
the core and plugin checks.
