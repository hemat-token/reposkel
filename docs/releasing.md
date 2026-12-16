# Releasing

Releases are automatic: pushing a tag `vX.Y.Z` builds the package, creates a GitHub Release and
publishes to PyPI. Publishing uses PyPI **trusted publishing**, so no password or token is stored.

## One-time setup

1. Create the project on PyPI: https://pypi.org/manage/account/publishing/ and add a **pending
   publisher** with these values:
   - PyPI project name: `reposkel`
   - Owner and repository: your GitHub user and the repository name
   - Workflow file: `release.yml`
   - Environment: `pypi`
2. In the GitHub repository, open **Settings, Environments**, create an environment named `pypi`
   and (optional but recommended) require a reviewer so a release needs one approval click.
3. Enable **Settings, Code security, Private vulnerability reporting** (SECURITY.md relies on it).

## Every release

1. Move the entries under **Unreleased** in `CHANGELOG.md` to a new `## [X.Y.Z]` heading.
2. Set the same version in `pyproject.toml` and `src/reposkel/__init__.py`.
3. Run `ruff check . && pytest` and `python -m reposkel check .`.
4. Commit, then tag and push:

   ```bash
   git tag vX.Y.Z
   git push origin main vX.Y.Z
   ```

The workflow refuses to publish when the tag and the package version differ.
