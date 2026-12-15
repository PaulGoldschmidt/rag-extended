# Terminal Basics for Linux Beginners

## What the terminal is on Ubuntu and Linux Mint

The terminal is a window where you control the computer by typing commands instead of clicking. Inside it runs a program called the shell (on Ubuntu and Linux Mint this is usually Bash). The shell reads each line you type, runs the matching program and prints the result as text.

If you come from Windows, think of it as a more capable version of the Command Prompt or PowerShell. You do not have to use the terminal: everyday tasks such as browsing, office work or installing apps from the Software Center work fine with the mouse. Still, many guides and forum answers give terminal commands, because a single command is often the fastest and most precise way to solve a problem.

To open a terminal on Ubuntu, press Ctrl+Alt+T or search for "Terminal" in the Activities overview. On Linux Mint the same shortcut works, and you also find the terminal in the main menu.

## Finding your way around: pwd, ls and cd

The terminal always works inside one folder, the current directory. When you open a new terminal on Ubuntu, this is your home folder (for example `/home/anna`), which the shell also abbreviates as `~`.

- `pwd` (print working directory) shows the folder you are currently in.
- `ls` lists the files and folders in the current directory. `ls -l` adds details like size and date, and `ls -a` also shows hidden files whose names start with a dot.
- `cd` (change directory) moves you to another folder.

```bash
pwd
ls -l
cd Documents
cd ..
cd ~
```

`cd ..` goes up one level, and `cd ~` (or just `cd` on its own) brings you back to your home folder. Keep in mind that Linux distinguishes upper and lower case, so `Documents` and `documents` are different names. If a folder name contains spaces, put it in quotes, for example `cd "My Files"`.

## Working with files in the terminal

These commands create, copy, move and remove files on Ubuntu and every other Linux system:

- `mkdir` creates a new folder.
- `cp` copies a file. Add `-r` to copy a whole folder with its contents.
- `mv` moves a file or renames it.
- `rm` deletes a file.
- `cat` prints a short text file, and `less` lets you scroll through a long one (press q to leave).

```bash
mkdir projects
cp notes.txt notes-backup.txt
mv notes-backup.txt projects/
rm old-draft.txt
```

Be careful with `rm`: files deleted in the terminal do not go to the trash, so they are gone right away. As a beginner, you can use `rm -i`, which asks for confirmation before each file is removed.

## Administrator rights with sudo

Some tasks change the whole system, for example installing software or updating packages. For those, you put `sudo` in front of the command. It runs that one command with administrator rights, similar to confirming a UAC prompt on Windows. On Ubuntu and Linux Mint, sudo asks for your own user password. While you type it, nothing appears on screen (not even stars), which is normal.

The most common example is updating the system with the apt package manager:

```bash
sudo apt update
sudo apt upgrade
```

`sudo apt update` refreshes the list of available packages, and `sudo apt upgrade` installs the newer versions. Only use sudo when a command really needs it, and only run commands you understand or that come from a source you trust.

## Getting help and useful shortcuts in the terminal

You do not need to memorize every option. Linux has built-in help:

- `man ls` opens the manual page for `ls` (scroll with the arrow keys, press q to quit).
- `ls --help` prints a shorter summary for most commands.

A few keyboard tricks make the terminal on Ubuntu much more comfortable:

- Tab completes file names and commands, so you rarely need to type them in full.
- The up arrow brings back earlier commands.
- Ctrl+C stops a command that is still running.
- Ctrl+Shift+C and Ctrl+Shift+V copy and paste, because plain Ctrl+C is reserved for stopping commands.
- `clear` (or Ctrl+L) empties the screen.

With pwd, ls, cd, the file commands and sudo, you can already follow most beginner guides for Ubuntu and Linux Mint.
