# Embedded Linux Journal

Professional documentation of my study and preparation as a remote embedded
Linux developer, based on *Mastering Embedded Linux* (Frank Vasquez & Chris
Simmonds). Written in Markdown (MyST) and built with Sphinx — the same
documentation engine the Linux kernel uses.

## Structure

```
embedded-linux-journal/
├── source/
│   ├── conf.py            # Sphinx + MyST configuration
│   ├── index.md           # home page
│   ├── labs.md            # landing (glob toctree -> labs/*)
│   ├── labs/              # reproducible hands-on work
│   ├── lessons.md
│   ├── lessons/           # distilled lessons learned
│   ├── notes.md
│   ├── notes/             # raw, chronological capture
│   └── references.md      # index of datasheets and links
├── templates/             # templates used by `doc-new`
├── scripts/doc-new        # creates entries with metadata pre-filled
├── requirements.txt
├── Makefile
└── .github/workflows/docs.yml   # GitHub Pages deploy
```

Sections use a `toctree` with `:glob:`, so **any new file shows up on the site
without touching the index**.

## Getting started

```console
$ python3 -m venv .venv && source .venv/bin/activate
$ pip install -r requirements.txt
$ make html          # build to build/html
$ make serve         # live-reload preview
```

Requires `python3-venv` (`sudo apt install python3-venv`).

## Workflow with `doc-new`

Link the script onto your PATH once:

```console
$ ln -s "$PWD/scripts/doc-new" ~/.local/bin/doc-new
```

Then create entries with the reproducibility metadata already filled in:

```console
$ doc-new lab    "Compile the kernel for the BeaglePlay"
$ doc-new lesson "Device Tree: overlays vs. static nodes"
$ doc-new note   "Questions about PREEMPT_RT"
```

- `lab` and `lesson` are numbered (`01-`, `02-`…); `note` gets a date prefix.
- It auto-detects date, host, and toolchain.
- `doc-new` finds the repo automatically as long as you run it from anywhere
  inside the repo. You can also force a path with `JOURNAL_DIR=...`.
- If you export `BOARD_HOST` (with an SSH key to the board), it also reads the
  BeaglePlay's kernel:

```console
$ export BOARD_HOST=debian@192.168.100.215
$ doc-new lab "Test a kernel module"
```

> Use an SSH key to the board rather than a password: `doc-new` requires it
> (`BatchMode`), and it's better practice anyway.

## Deploy

On push to `main`, the workflow builds and publishes to GitHub Pages. Enable
Pages under *Settings → Pages → Source: GitHub Actions*. Adjust the user in
`source/conf.py` (`source_repository`) if your handle is not `sano`.
