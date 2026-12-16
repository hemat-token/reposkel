[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "@@slug@@"
version = "0.1.0"
description = @@description_q@@
readme = "README.md"
requires-python = ">=3.10"
license = "@@license@@"
license-files = ["LICENSE"]
authors = [{ name = @@author_q@@ }]
classifiers = [
    "Programming Language :: Python :: 3",
    "Operating System :: OS Independent",
]
dependencies = []
# TODO(AI): Add a [project.urls] table (Homepage, Issues, Changelog) once the repository URL is known.

[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.6"]

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
