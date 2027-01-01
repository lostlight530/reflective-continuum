# GitHub Actions workflow definitions

[Pages](pages.yml) defines only static site publication: the build job copies the existing index.html into a Pages artifact, and the deploy job publishes that artifact. On relevant pull requests the existing build job runs only the targeted static Pages reader regression in `tests/test_repository.py`, checking the two independent disclosure lanes, source routing, bilingual labels and linked documentation. Main publication also runs the same check before packaging; PRs skip all Pages configuration, packaging, upload and deployment. It does not execute the Python runtime suite or validate scientific results.

The YAML files own actual triggers, action pins, permissions, and steps. Update only when confirmed delivery requirements change. [Maintenance](../../GOVERNANCE/MAINTENANCE.md) distinguishes configured jobs, actual runs and acceptance; no run is created here.
