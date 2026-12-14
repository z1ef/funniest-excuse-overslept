// Entry for make.fun bounty u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.
// program/v1 file channel: writes the one-line excuse to /output/entry.txt.
// Deterministic, no network, no stdin/stdout use, never touches /output itself.

import { writeFileSync } from "node:fs";

const LINE =
  "Sorry, Mr. Park: at 7 I told my alarm 'I quit,' rolled over, and woke up still employed by you.";

writeFileSync("/output/entry.txt", LINE, "utf-8");
