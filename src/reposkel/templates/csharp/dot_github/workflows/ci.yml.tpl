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
      - uses: actions/checkout@v7
      - uses: actions/setup-dotnet@v4
        with:
          dotnet-version: "8.0.x"
      - run: dotnet restore
      - run: dotnet build --no-restore
      - run: dotnet test --no-build --verbosity normal

  # Dogfooding: generate STRUCTURE.md using projdoc
  projdoc:
    continue-on-error: true
    name: Generate STRUCTURE.md (projdoc)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.11"
      - name: Install projdoc
        run: pip install git+https://github.com/hemat-token/projdoc_repo@master
      - name: Generate STRUCTURE.md
        run: python -m projdoc . --lang en -o STRUCTURE.md
      - name: Upload STRUCTURE.md
        uses: actions/upload-artifact@v7
        with:
          name: structure-md
          path: STRUCTURE.md
          retention-days: 7

  # Dogfooding: self-navigate C# sources using source-navigator
  source-navigator:
    continue-on-error: true
    name: Self-navigate C# (source-navigator)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.11"
      - name: Install source-navigator
        run: pip install git+https://github.com/hemat-token/source-navigator@master
      - name: Run source-navigator (dry-run)
        run: python -m source_navigator . --dry-run
        continue-on-error: true

  # Dogfooding: analyze test logs using runbook-tool
  runbook:
    continue-on-error: true
    name: Analyze test logs (runbook-tool)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.11"
      - name: Install runbook-tool
        run: pip install git+https://github.com/hemat-token/runbook-tool@master
      - name: Run tests to generate logs
        run: dotnet test --no-build --verbosity normal 2>&1 | tee dotnet-test.log || true
      - name: Run runbook-tool on dotnet test log
        run: |
          python -m runbookgen . --log-file dotnet-test.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v7
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7