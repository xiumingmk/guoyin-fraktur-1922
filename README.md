# Guoyin Fraktur 1922

A blackletter font for zhuyin (注音, bopomofo).

<img src="images/letters.png" width="480" alt="The 37 letters of zhuyin with the five tone marks">

## The 1922 book

國音字母書法體式 (教育部 decree, 中華書局, Shanghai, 1922) shows how to write and print zhuyin. One page of its appendix has the letters in what it calls 美術體, modelled on German blackletter ("仿照德文式的花體字"). This font is based on that page. The letters were drawn again, not traced.

<img src="images/book-1922.jpg" width="420" alt="Page 2 of the appendix of 國音字母書法體式, with zhuyin in blackletter">

國音字母書法體式, 中華書局 1922, appendix, page 2. The MIT licence covers the font, not this picture.

## The fonts

There are five. Each comes as a .ttf for the computer and a .woff2 for web pages.

| Font | What it does |
| --- | --- |
| Guoyin Fraktur 1922 | Ordinary letters. The 37 letters used for Mandarin, 38 more for Taiwanese, Cantonese and other languages, and the tone marks. |
| Guoyin Fraktur 1922 Blocks | Turns each Mandarin syllable into one block. |
| Guoyin Fraktur 1922 Blocks Hokkien | The same for Hokkien (Taiwanese) and Mandarin. |
| Guoyin Fraktur 1922 Blocks Hakka | The same for Hakka and Mandarin. |
| Guoyin Fraktur 1922 Blocks Cantonese | The same for Cantonese and Mandarin. |

The blocks are meant for readings printed small beside characters:

<img src="images/hokkien.png" width="480" alt="The first lines of the Analects with Hokkien readings above the characters">

## Install

Download [the zip](https://github.com/xiumingmk/guoyin-fraktur-1922/raw/main/guoyin-fraktur-1922-1.0.zip). Open the files in `fonts/desktop` and click Install.

## Type

Type the letters of a syllable, then the tone mark, for example ㄒㄩㄝˊ. Put a space between syllables, or they may join into one block. The neutral tone mark also goes last: ㄗ˙. The tone marks are ˉ ˊ ˇ ˋ ˙ ˪ ˫ ˆ.

There is no punctuation and no Latin alphabet in the fonts.

## Use on a web page

```css
@font-face { font-family: "Guoyin Fraktur Blocks"; src: url("fonts/web/guoyin-fraktur-1922-blocks.woff2") format("woff2"); }
rt { font-family: "Guoyin Fraktur Blocks"; font-size: .6em; white-space: nowrap; }
ruby { ruby-align: center; }
```

For vertical text add `writing-mode: vertical-rl; text-orientation: upright`. `example.html` shows both directions. Vertical text was tested in Chrome, not in Safari.

## How it was drawn

A program writes each stroke with a simulated flat pen held at one angle. The pointed ends of the strokes were added as curves. Claude Opus 5.6 wrote the program, and I chose and corrected the letters. The program is in `src`.

## Licence

MIT, © 2026 樺修朙 Maxim Klyashtornyy. See `LICENSE`.
