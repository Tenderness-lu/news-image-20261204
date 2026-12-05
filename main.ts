// make.fun news-image-20261204 entry (Node, standard library only).
// Copies the entry.png beside this file to $MAKEFUN_OUTPUT_DIR/entry.png,
// defaulting to /output/entry.png.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
