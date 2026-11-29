---
title: Release Preparation
summary: Checklist for preparing and verifying a tagged source release.
---

# Release preparation

The repository root is the source package root. Keep the manifest, installer entry points, license, and README at that root; the installable content directories are canonical paths used by the installer and referenced by pack instructions. See the [repository map](../../README.md#explore-the-pack). Do not add another enclosing `root/` directory to a release archive.

## Before creating a tag

1. Review the changes and confirm a clean working tree after committing the release candidate. Choose the release version deliberately and update `MANIFEST.json` and release notes together; the existing manifest version is not evidence that a new release has been approved.
2. Run from the repository root:

   ```text
   python scripts/check_pack.py
   python -m unittest discover -s tests -v
   python -m unittest discover -s evaluation -p 'test_*.py' -v
   ```

3. Preview and test portable and representative native installation in disposable existing project directories. Verify installed files and bundled references without relying on the original checkout. Confirm repeat installs preserve existing files and `--force` creates backups.
4. Verify the Windows and Unix wrappers in their respective environments. Record actual operating systems, versions, commands, outcomes, and any checks not run.
5. Follow the [client verification plan](../plans/client-verification-plan.md). Only claim live discovery, invocation, and client or provider support when backed by recorded smoke-test evidence. The current client discovery and invocation claims remain unverified.
6. Review the manifest, license, dependency and research provenance, placeholder configuration, links, and release notes. Do not include secrets, local backups, or generated caches. Check the packaged source archive in a clean location and run the same validation and an installation preview from the extracted package.
7. After the release owner approves the version and evidence, create and publish the tag and release using the project's chosen release process. Do not move or overwrite existing tags.

## Known limits

This is a source and instruction pack; it does not ship a standalone orchestration runtime. Project-level packaging tests do not prove native client behavior. The MCP configuration is illustrative and third-party skill identifiers remain unverified. See the [compatibility plan](../plans/client-compatibility-plan.md) and [research provenance](../../research/README.md) for details.
