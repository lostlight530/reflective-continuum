# GitHub Actions workflow definitions

[Pages](pages.yml) defines only static site publication: the build job copies the existing index.html into a Pages artifact, and the deploy job publishes that artifact. It does not run the Python suite or schema validation.

The YAML files own actual triggers, action pins, permissions, and steps. Update only when confirmed delivery requirements change. [Maintenance](../../GOVERNANCE/MAINTENANCE.md) distinguishes configured jobs, actual runs and acceptance; no run is created here.
