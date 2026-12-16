name: CI

on:
  push:
    branches: [@@branch@@]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: dtolnay/rust-toolchain@stable
        with:
          components: clippy, rustfmt
      - run: cargo fmt --check
      - run: cargo clippy --all-targets -- -D warnings
      - run: cargo test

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

  # Dogfooding: analyze test logs using runbook-tool
  runbook:
    name: Analyze test logs (runbook-tool)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install runbook-tool
        run: pip install git+https://github.com/hemat-token/runbook-tool@main
      - name: Run tests to generate logs
        run: cargo test 2>&1 | tee cargo-test.log || true
      - name: Run runbook-tool on cargo test log
        run: |
          python -m runbookgen . --log-file cargo-test.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v4
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7