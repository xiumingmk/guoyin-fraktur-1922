#!/bin/sh
# Builds the five fonts into ../fonts. Run it in this folder. The blocks take about ten minutes.
set -e
mkdir -p out/fonts
python3 letters/build.py out/letters                                      # the letter font
NIBW=92 EXTRA=extra-92.json python3 letters/build.py out/single           # the same letters with a thinner pen, for the block fonts
python3 blocks/vertical.py                                                # vertical forms for the letter font
python3 blocks/blk.py                                                     # the four block fonts
python3 blocks/names.py                                                   # names, licence, .woff2
python3 check.py
