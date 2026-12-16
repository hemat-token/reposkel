import assert from "node:assert/strict";
import { test } from "node:test";

import { hello } from "../src/index.js";

test("hello returns a greeting", () => {
  assert.equal(hello("world"), "Hello, world!");
});
