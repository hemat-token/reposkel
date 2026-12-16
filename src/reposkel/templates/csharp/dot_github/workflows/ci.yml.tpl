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
      - uses: actions/setup-dotnet@v4
        with:
          dotnet-version: "0.0.x" # TODO(AI): set to the same major version as the TargetFramework in Directory.Build.props
      - run: dotnet restore tests/@@camel@@.Tests
      - run: dotnet test tests/@@camel@@.Tests --no-restore
