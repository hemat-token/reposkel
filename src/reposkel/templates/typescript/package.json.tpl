{
  "name": "@@slug@@",
  "version": "0.1.0",
  "description": @@description_q@@,
  "type": "module",
  "main": "dist/src/index.js",
  "types": "dist/src/index.d.ts",
  "files": ["dist/src"],
  "scripts": {
    "build": "tsc",
    "test": "tsc && node --test \"dist/**/*.test.js\""
  },
  "author": @@author_q@@,
  "license": "@@license@@",
  "engines": {
    "node": ">=22"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "typescript": "^5.6.0"
  }
}
