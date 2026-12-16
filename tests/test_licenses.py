import pytest

from reposkel.licenses import LICENSE_NAMES, LICENSES, render_license
from reposkel.scaffold import Project, ScaffoldError, create


def test_every_license_has_a_friendly_name():
    assert set(LICENSES) == set(LICENSE_NAMES)


@pytest.mark.parametrize("spdx", sorted(LICENSES))
def test_license_renders(spdx):
    text = render_license(spdx, 2026, "Ada")
    assert len(text) > 500
    assert "{year}" not in text and "{author}" not in text


def test_short_licenses_carry_copyright_line():
    assert "Copyright (c) 2026 Ada" in render_license("MIT", 2026, "Ada")


@pytest.mark.parametrize(
    ("spdx", "needle"),
    [
        ("Apache-2.0", "Apache License"),
        ("GPL-3.0-only", "GNU GENERAL PUBLIC LICENSE"),
        ("AGPL-3.0-only", "AFFERO"),
        ("MPL-2.0", "Mozilla Public License"),
        ("GPL-3.0-or-later", "GNU GENERAL PUBLIC LICENSE"),
        ("AGPL-3.0-or-later", "AFFERO"),
        ("LGPL-2.1-only", "GNU LESSER GENERAL PUBLIC LICENSE"),
        ("EUPL-1.2", "European Union Public Licence"),
    ],
)
def test_canonical_texts_are_verbatim(spdx, needle):
    assert needle in render_license(spdx, 2026, "Ada")


@pytest.mark.parametrize("spdx", ["BSD-2-Clause", "0BSD", "Zlib"])
def test_new_short_licenses_carry_copyright_line(spdx):
    assert "2026 Ada" in render_license(spdx, 2026, "Ada") or "2026, Ada" in render_license(spdx, 2026, "Ada")


def test_license_flows_into_project(tmp_path):
    create(Project(name="x", license="Apache-2.0", project_type="python"), tmp_path / "p")
    assert "Apache License" in (tmp_path / "p/LICENSE").read_text()
    assert 'license = "Apache-2.0"' in (tmp_path / "p/pyproject.toml").read_text()
    assert "Apache License 2.0" in (tmp_path / "p/README.md").read_text()


def test_unknown_license_rejected():
    with pytest.raises(ScaffoldError):
        Project(name="x", license="WTFPL")
