# Opening ZIP and TAR.GZ Archives on Linux

## What ZIP, TAR and TAR.GZ files are

On Windows you mostly meet ZIP files, and Windows Explorer opens them without extra software. On Linux you will see ZIP files too, but also files ending in .tar, .tar.gz, .tgz, .tar.bz2 or .tar.xz. These are very common for source code, backups and downloads made for Linux.

The idea behind them is simple:

- tar bundles many files and folders into one single file (a "tarball"), but does not compress it.
- gzip, bzip2 or xz then compress that single file. This is where the second ending comes from: .gz, .bz2 or .xz.
- A .tgz file is just a shorter name for .tar.gz.
- A ZIP file does both steps in one format, the same as on Windows.

Ubuntu and Linux Mint can open all of these formats out of the box. You do not need to install a tool like WinRAR or 7-Zip for normal ZIP and TAR archives.

## Extracting archives with the file manager on Ubuntu and Linux Mint

The easiest way is the graphical file manager, which works much like Windows Explorer:

- On Ubuntu, open the Files app (also called Nautilus), right-click the archive and choose the extract entry. Depending on the Ubuntu version it is called "Extract" or "Extract Here". The content lands in a new folder next to the archive.
- On Linux Mint, the file manager is called Nemo. Right-click the archive and choose "Extract Here", or "Extract to" if you want to pick a target folder.
- On desktops with KDE Plasma (for example Kubuntu), the file manager Dolphin offers the same options in its right-click menu.

If you only want to look inside an archive without unpacking it, right-click it and open it with the Archive Manager. There you can browse the content and drag single files out.

## Extracting ZIP files in the terminal on Ubuntu

In the terminal, ZIP files are handled by the unzip command. To extract a ZIP file into the current folder:

```bash
unzip archive.zip
```

To extract it into a separate folder (it is created if it does not exist yet):

```bash
unzip archive.zip -d myfolder
```

To only list the content without extracting anything:

```bash
unzip -l archive.zip
```

If your system reports that unzip is not found, install it with apt:

```bash
sudo apt install unzip
```

## Extracting TAR.GZ and other tar archives in the terminal

For tar archives you use the tar command. The letters after tar are options: x means extract, f means "the next word is the file name", z stands for gzip, j for bzip2 and a capital J for xz.

```bash
tar xzf archive.tar.gz
tar xjf archive.tar.bz2
tar xJf archive.tar.xz
```

On Ubuntu and Linux Mint, tar recognizes the compression by itself when extracting, so the short form works for all of these variants:

```bash
tar xf archive.tar.gz
```

To see what is inside before you unpack it, replace x with t (for "table of contents"):

```bash
tar tf archive.tar.gz
```

To extract into a specific folder, create the folder first and add -C followed by the folder name:

```bash
mkdir myfolder
tar xf archive.tar.gz -C myfolder
```

Tip: adding v (as in tar xvf) prints every file name while extracting, which helps you see where the files ended up.

## Creating your own archives on Linux

You can also pack files yourself. In the file manager, select files or a folder, right-click and choose "Compress". You can then pick a format such as .zip or .tar.gz. A ZIP file is the safest choice if you want to send files to someone who uses Windows.

In the terminal, c means create. This command packs the folder "project" into a compressed tar.gz archive:

```bash
tar czf project.tar.gz project
```

For a ZIP archive, use the zip command with -r so that subfolders are included (install it with sudo apt install zip if it is missing):

```bash
zip -r project.zip project
```

Keep in mind: extracting an archive never deletes the original file, so you can always try again if something went to the wrong folder.
