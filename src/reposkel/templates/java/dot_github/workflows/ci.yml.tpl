name: CI

on:
  push:
    branches: [@@branch@@]
  pull_request:

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "17"
          cache: maven
      - run: mvn -B verify

  # Dogfooding: generate STRUCTURE.md using projdoc
  projdoc:
    name: Generate STRUCTURE.md (projdoc)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install projdoc
        run: pip install git+https://github.com/hemat-token/projdoc@main
      - name: Generate STRUCTURE.md
        run: python -m projdoc . --lang en -o STRUCTURE.md
      - name: Upload STRUCTURE.md
        uses: actions/upload-artifact@v4
        with:
          name: structure-md
          path: STRUCTURE.md
          retention-days: 7

  # Dogfooding: analyze build logs using runbook-tool
  runbook:
    name: Analyze build logs (runbook-tool)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install runbook-tool
        run: pip install git+https://github.com/hemat-token/runbook-tool@main
      - name: Run build to generate logs
        run: mvn -B verify 2>&1 | tee maven.log || true
      - name: Run runbook-tool on maven log
        run: |
          python -m runbookgen . --log-file maven.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v4
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7