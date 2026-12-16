name: CI

on:
  push:
    branches: [@@branch@@]
  pull_request:

permissions:
  contents: read

jobs:
  build:
    runs-on: macos-latest
    steps:
      - uses: actions/checkout@v7
      - uses: maxim-lobanov/setup-xcode@v1
        with:
          xcode-version: "15.4"
      - run: xcodebuild -scheme "{{project_name}}" -destination "platform=iOS Simulator,name=iPhone 15" build test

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

  # Dogfooding: self-navigate Swift sources using source-navigator
  source-navigator:
    continue-on-error: true
    name: Self-navigate Swift (source-navigator)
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
        run: xcodebuild -scheme "{{project_name}}" -destination "platform=iOS Simulator,name=iPhone 15" test 2>&1 | tee xcode-test.log || true
      - name: Run runbook-tool on xcode test log
        run: |
          python -m runbookgen . --log-file xcode-test.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v7
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7