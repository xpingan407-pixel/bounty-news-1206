import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1048576;
const SIZE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = join(here, 'entry.png');
const destination = join(outDir, 'entry.png');


try {
  const size = statSync(source).size;
  if (size > MAX_BYTES) throw new Error(`source file exceeds 1 MiB (${size} bytes)`);

  const signature = readFileSync(source).subarray(0, 8);
  const pngSignature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!signature.equals(pngSignature)) throw new Error('source file does not have a valid PNG signature');

  mkdirSync(outDir, { recursive: true });
  copyFileSync(source, destination);
  console.error(`${destination} ${size} bytes`);
} catch (error) {
  const message = error instanceof Error ? error.message : String(error);
  console.error(`Failed to copy PNG: ${message}`);
  process.exit(1);
}
