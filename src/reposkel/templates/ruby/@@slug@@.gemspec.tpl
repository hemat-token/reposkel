require_relative "lib/@@package@@/version"

Gem::Specification.new do |spec|
  spec.name = "@@slug@@"
  spec.version = @@camel@@::VERSION
  spec.authors = [@@author_q@@]
  spec.summary = @@description_q@@
  spec.license = "@@license@@"
  spec.required_ruby_version = ">= 3.1"
  spec.files = Dir["lib/**/*.rb"] + %w[README.md LICENSE CHANGELOG.md]
  spec.require_paths = ["lib"]
  # TODO(AI): Add spec.homepage and spec.metadata (source_code_uri, changelog_uri) once the repository URL is known.
end
