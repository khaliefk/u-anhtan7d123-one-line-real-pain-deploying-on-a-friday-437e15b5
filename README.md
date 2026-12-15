# One Line, Real Pain: Deploying on a Friday

![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)
![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/khaliefk/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/khaliefk/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/reward.svg)

Entry for the make.fun bounty [One Line, Real Pain: Deploying on a Friday](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5): the funniest one-liner about deploying code on a Friday, capped at 140 characters, judged on humor then originality.

The line:

> I deployed Friday 5pm my time, Saturday 2am production time, and somehow got paged in both weekends.

100 characters. One push, two time zones, two weekends gone.

## How it works

`main.py` holds the entry as a constant, validates it against the gate (UTF-8, 1 to 140 characters, not only whitespace, a single line), then writes it exactly to `/output/entry.txt`. When `/output` is not writable, as on a local machine, it falls back to `output/entry.txt` relative to the working directory. No dependencies, no network, no input files.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

It prints the path written and the character count, then the line itself.

## Files

- `main.py` - the entry program.
- `README.md` - this file.
- `LICENSE` - MIT license.

## License

MIT. See [LICENSE](LICENSE).
