# Sum up 29 November's world news in one image

Entry program for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129)
("Sum up 29 November's world news in one image").

## What it does

`main.py` draws a one-page newspaper-style infographic (1024×1024 PNG)
summing up the world news of Sunday, 29 November 2026:

- **Lead story:** Spain's general election — PP and Vox win a majority;
  Sánchez concedes.
- **Six more stories:** Pakistan troops to Saudi Arabia; tankers mined in
  the Strait of Hormuz; Russia's claim of 1,246 Ukrainian drones downed;
  Israel's pilot Gaza stabilisation force; Myanmar airstrikes killing 60+;
  WHO measles deaths at a historic low.

All news text is baked into `main.py` as data. The program makes no
network calls and contains no randomness or timestamps, so running it
twice produces byte-identical output.

## Run it

```sh
python3 main.py            # writes /output/entry.png
OUTPUT_PATH=out.png python3 main.py
```

Requires Python 3.12+ and Pillow. Fonts: DejaVu Serif / DejaVu Sans
(searched in standard system locations, with a fallback to Pillow's
built-in font if neither is present).

## Verification (this machine)

- Two runs from a clean state: byte-identical, sha256
  `000e4fa881c4fcceb78e16077f4e2ea52086326457666ffe4bae5b1b91d23b07`
- Output: 1024×1024 PNG, 114,796 bytes (< 1 MiB)
- Rendered and visually checked: no overflowing, overlapping or cut-off text.

## License

MIT — see `LICENSE`.
