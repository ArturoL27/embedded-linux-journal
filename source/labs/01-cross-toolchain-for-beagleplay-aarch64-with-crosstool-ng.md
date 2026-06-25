# Cross-toolchain for BeaglePlay (aarch64) with crosstool-NG

:::{admonition} Reproducibility
:class: note

- **Date:** 2026-06-25
- **Board:** BeaglePlay
- **Kernel (board):** 5.10.153-ti-arm64-r86
- **Yocto:** Scarthgap 5.0
- **Toolchain:** gcc (Debian 14.2.0-19) 14.2.0
- **Host:** Linux 6.12.94+deb13-amd64
:::

## Objective

Produce and verify a cross-compiler that runs on my x86-64 host but emits
binaries for the BeaglePlay's 64-bit Arm Cortex-A53 (aarch64). Without a working
toolchain there is no bootloader, kernel, or root filesystem — this is the
foundation the rest of the book builds on.

## Procedure

Built with crosstool-NG, following the book's toolchain chapter.
```console
# 1. Build dependencies (Debian 13 Trixie)
$ sudo apt-get install autoconf automake bison bzip2 cmake flex g++ gawk gcc gettext git gperf help2man libstdc++6 libtool libtool-bin libncurses-dev make patch texinfo unzip wget xz-utils

# 2. Get and bootstrap crosstool-NG
$ git clone https://github.com/crosstool-ng/crosstool-ng
$ cd crosstool-ng
$ ./bootstrap && ./configure --enable-local && make

# 3. Pick a sample close to the target, then configure
$ ./ct-ng list-samples | grep aarch64
$ ./ct-ng aarch64-unknown-linux-gnu
$ ./ct-ng menuconfig          # set glibc + kernel-headers versions

# 4. Build (takes a while)
$ ./ct-ng build

The finished toolchain lands in `~/x-tools/aarch64-unknown-linux-gnu/`:
$ export PATH="$HOME/x-tools/aarch64-unknown-linux-gnu/bin:$PATH"
```


## Output / verification

Compile a test program and confirm it targets aarch64, not the host:

```console
$ echo 'int main(){return 42;}' > hello.c
$ aarch64-unknown-linux-gnu-gcc -o hello hello.c
$ file hello
# REPLACE — should report: ELF 64-bit LSB ... ARM aarch64
$ aarch64-unknown-linux-gnu-readelf -h hello | grep Machine
# REPLACE — should report: Machine: AArch64
```

Run it on the board to prove the whole chain works end to end:

```console
$ scp hello debian@<board-ip>:~
$ ssh debian@<board-ip> './hello; echo $?'
# REPLACE — should print: 42
```

## What broke and how I fixed it

REPLACE — this is the most valuable section; write what actually went wrong for
you. Common candidates if you need a prompt:
- a missing build dependency (help2man, libtool-bin) → install and re-run
- ./ct-ng build failed fetching a component → retry or set a mirror
- the binary ran on the host but segfaulted on the board → glibc / kernel-headers
  version too new for the board's running kernel

## Why it matters

A cross-toolchain is four pieces working together: binutils, the C compiler, the
C library (glibc here), and the kernel headers. The C-library and header versions
must be old enough for the target's kernel, or a binary that links cleanly on the
host still crashes on the board. Knowing this is what separates "it compiled" from
"it runs on the hardware" — exactly what a reviewer at an embedded shop will probe.

## Upstream and references

- crosstool-NG: https://crosstool-ng.github.io/
- BeaglePlay (TI AM62x, Cortex-A53): https://www.beagleboard.org/boards/beagleplay
- *Mastering Embedded Linux Development* (4th ed.), toolchains chapter
