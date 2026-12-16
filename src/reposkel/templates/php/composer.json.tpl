{
  "name": "@@owner_lower@@/@@slug@@",
  "description": @@description_q@@,
  "type": "library",
  "license": "@@license@@",
  "authors": [{ "name": @@author_q@@ }],
  "require": {
    "php": ">=8.1"
  },
  "require-dev": {
    "phpunit/phpunit": "^10.5"
  },
  "autoload": {
    "psr-4": {
      "@@camel@@\\": "src/"
    }
  },
  "autoload-dev": {
    "psr-4": {
      "@@camel@@\\Tests\\": "tests/"
    }
  },
  "scripts": {
    "test": "phpunit"
  }
}
