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
      matrix:
        php-version: ["8.2", "8.3"]
    steps:
      - uses: actions/checkout@v7
      - uses: shivammathur/setup-php@v2
        with:
          php-version: ${{ matrix.php-version }}
          extensions: mbstring, intl, pdo, pdo_mysql, xdebug
      - run: composer install --no-progress
      - run: composer run-script lint
      - run: composer run-script test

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

  # Dogfooding: self-navigate PHP sources using source-navigator
  source-navigator:
    continue-on-error: true
    name: Self-navigate PHP (source-navigator)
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
        run: composer run-script test 2>&1 | tee php-test.log || true
      - name: Run runbook-tool on php test log
        run: |
          python -m runbookgen . --log-file php-test.log --format markdown,ai --output runbook-out || true
      - name: Upload runbook
        uses: actions/upload-artifact@v7
        with:
          name: runbook
          path: runbook-out/
          retention-days: 7