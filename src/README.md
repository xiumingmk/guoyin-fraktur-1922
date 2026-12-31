# Building the fonts

    pip install -r requirements.txt
    sh build.sh

This writes the five fonts into `../fonts` and then checks every syllable with every tone mark. It takes about ten minutes on four cores.

- `letters/`: the letter font. `nib.py` is the pen, `letters.py` holds the path of the pen for each of the 37 letters, `build.py` sets widths, kerning and vertical text. `extra.json` has the outlines of the 38 other letters and the tone marks, `extra-92.json` the same with a thinner pen.
- `blocks/`: the block fonts. `syllables.py` lists the syllables of each language. `man.py`, `can.py`, `flat.py`, `hak.py` and `hok.py` arrange the letters of a syllable in a block. `tonepos.py` places the tone marks in vertical text. `blk.py` puts the fonts together. The other files hold the pen paths of the letters and marks.
