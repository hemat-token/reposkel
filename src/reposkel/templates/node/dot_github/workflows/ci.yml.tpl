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
    strategy:
      fail-fast: false
      matrix:
        node-version: ["22", "24"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
      - run: npm install
      - run: npm run lint --if-present
      - run: npm test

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
        run: npm test 2>&1 | tee npm-test.log || true
      - name: Run runbook-tool on npm test log
        run: |
          python -m runbookgen . --log-file npm-test.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v4
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7