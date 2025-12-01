# Release Process

This document describes how to create a new release of Python Code Mentor.

## Version Numbering

We follow [Semantic Versioning](https://semver.org/):
- **MAJOR.MINOR.PATCH** (e.g., 1.2.3)
- **MAJOR**: Breaking changes
- **MINOR**: New features (backwards compatible)
- **PATCH**: Bug fixes (backwards compatible)

## Pre-Release Checklist

Before creating a release:

- [ ] All tests pass locally
- [ ] All tests pass on CI
- [ ] Documentation is up to date
- [ ] CHANGELOG.md is updated
- [ ] Version number is bumped in `pyproject.toml`
- [ ] All features are tested
- [ ] Examples work correctly

## Release Steps

### 1. Update Version Number

Edit `pyproject.toml`:
```toml
[project]
version = "0.2.0"  # Update this
```

### 2. Update CHANGELOG.md

Add a new section for the release:
```markdown
## [0.2.0] - 2025-12-01

### Added
- New feature X
- New feature Y

### Fixed
- Bug fix A
- Bug fix B

[0.2.0]: https://github.com/kelleyblackmore/Code-mentor-python/compare/v0.1.0...v0.2.0
```

### 3. Commit Changes

```bash
git add pyproject.toml CHANGELOG.md
git commit -m "Bump version to 0.2.0"
git push origin main
```

### 4. Create and Push Tag

```bash
# Create annotated tag
git tag -a v0.2.0 -m "Release version 0.2.0"

# Push tag to GitHub
git push origin v0.2.0
```

### 5. Automated Release

The GitHub Action will automatically:
1. Build the package
2. Create a GitHub Release
3. Extract release notes from CHANGELOG.md
4. Attach distribution files
5. (Optional) Publish to PyPI

### 6. Verify Release

1. Check GitHub Releases page
2. Download and test the package
3. Verify release notes are correct

## Publishing to PyPI (Optional)

### First-Time Setup

1. Create account on [PyPI](https://pypi.org/)
2. Generate API token
3. Add token to GitHub Secrets as `PYPI_TOKEN`
4. Uncomment the PyPI upload step in `.github/workflows/release.yml`

### Manual Publishing

If needed, publish manually:

```bash
# Build the package
python -m build

# Check the distribution
twine check dist/*

# Upload to Test PyPI first
twine upload --repository testpypi dist/*

# Test installation
pip install --index-url https://test.pypi.org/simple/ python-code-mentor

# Upload to PyPI
twine upload dist/*
```

## Release Types

### Patch Release (0.1.0 → 0.1.1)
- Bug fixes only
- No new features
- Quick turnaround

### Minor Release (0.1.0 → 0.2.0)
- New features
- Backwards compatible
- Update documentation

### Major Release (0.1.0 → 1.0.0)
- Breaking changes
- Significant new features
- Migration guide needed

## Hotfix Process

For critical bugs in production:

1. Create hotfix branch from tag:
   ```bash
   git checkout -b hotfix/0.1.1 v0.1.0
   ```

2. Fix the bug and test

3. Update CHANGELOG.md

4. Commit and tag:
   ```bash
   git commit -m "Fix critical bug X"
   git tag -a v0.1.1 -m "Hotfix: Fix critical bug X"
   ```

5. Merge back to main:
   ```bash
   git checkout main
   git merge hotfix/0.1.1
   git push origin main v0.1.1
   ```

## Post-Release Tasks

After releasing:

1. **Announce**: Post on discussions, social media, etc.
2. **Update docs**: Ensure documentation reflects new version
3. **Monitor**: Watch for issues from users
4. **Plan next release**: Start planning next version

## Release Checklist Template

Copy this for each release:

```markdown
## Release vX.Y.Z Checklist

### Pre-Release
- [ ] Tests pass locally
- [ ] Tests pass on CI
- [ ] Version bumped in pyproject.toml
- [ ] CHANGELOG.md updated
- [ ] Documentation updated
- [ ] Examples tested

### Release
- [ ] Changes committed
- [ ] Tag created and pushed
- [ ] GitHub Release verified
- [ ] Distribution files attached

### Post-Release
- [ ] Installation tested
- [ ] Release announced
- [ ] Issues monitored
- [ ] Next version planned
```

## Troubleshooting

### Tag already exists
```bash
# Delete local tag
git tag -d v0.1.0

# Delete remote tag
git push origin :refs/tags/v0.1.0

# Recreate tag
git tag -a v0.1.0 -m "Release 0.1.0"
git push origin v0.1.0
```

### Failed GitHub Action
1. Check the Action logs
2. Fix the issue
3. Delete the tag and recreate it
4. Push again

### Wrong version published
1. Yank the version from PyPI (if published)
2. Create a new patch version
3. Follow the release process again

## Version History

| Version | Date | Highlights |
|---------|------|------------|
| 0.1.0 | 2025-11-30 | Initial release |

---

For questions about the release process, open an issue or discussion on GitHub.
