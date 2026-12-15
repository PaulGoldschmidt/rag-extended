# When a Program Will Not Start or Keeps Crashing on Linux

On Windows, a crashing program usually shows a short dialog and then disappears. On Linux the useful details are almost always written somewhere, you just need to know where to look. This guide walks Ubuntu beginners through a calm, step by step approach. The same steps work on Linux Mint.

## Step 1: Start the Program from the Terminal

When you click an icon in the app menu, any error output is hidden from you. If you start the same program from the Terminal instead, its messages appear directly in the window. Often the last few lines already name the problem, for example a missing file, a missing library or a permission error.

Open a Terminal on Ubuntu with Ctrl+Alt+T and type the program's command name:

```bash
gimp
```

The command name is not always the same as the name in the menu. For programs installed with apt, you can find it in the matching `.desktop` file:

```bash
grep '^Exec' /usr/share/applications/*.desktop
```

For a Flatpak app (common on Linux Mint), run it like this, using the app ID shown by `flatpak list`:

```bash
flatpak run org.gimp.GIMP
```

Leave the Terminal open while you reproduce the crash, then read the final lines carefully.

## Step 2: Search for the Exact Error Message

Copy the most specific line of the error and search for it in quotation marks. Remove parts that only apply to your machine, such as your user name or a file path in your home folder. Community forums for Ubuntu and Linux Mint, and the bug tracker of the program itself, very often have a thread with the same message and a tested fix. Prefer answers that explain why a fix works over answers that just paste commands.

## Step 3: Read the System Log with journalctl

Linux keeps a central system log called the journal. Even when the Terminal shows nothing useful, the log may contain the reason for the crash. On Ubuntu, show the most recent entries with extra explanations:

```bash
journalctl -xe
```

Other helpful views of the log:

```bash
journalctl -b -p err
journalctl --since "10 minutes ago"
```

The first command lists only errors from the current boot, the second shows everything from the last few minutes. Press q to leave the viewer. If some entries are missing, run the command with `sudo` to see the complete log. On Ubuntu, crashed programs may also leave a crash report in the `/var/crash` folder.

## Step 4: Reset the Program's Settings on Ubuntu

Many crashes come from a damaged or outdated settings file in your home folder. Linux programs store their configuration in hidden folders, mostly `~/.config/<program>/`, sometimes also `~/.local/share/<program>/` or a dot folder directly in your home folder. In the Files app, press Ctrl+H to show hidden folders.

Instead of deleting the folder, rename it. The program then starts with fresh default settings, and you can still copy old data back later:

```bash
mv ~/.config/myprogram ~/.config/myprogram.backup
```

Replace `myprogram` with the real folder name. Close the program completely before you rename anything. If the program now works, the old settings were the cause.

## Step 5: Update or Reinstall the Package

Sometimes a broken update or an interrupted installation is the cause. First bring the system up to date:

```bash
sudo apt update
sudo apt upgrade
```

If the problem stays, reinstall the package. This replaces the program files but keeps your personal settings:

```bash
sudo apt install --reinstall <package>
```

For Snap packages on Ubuntu, you can return to the previous working version:

```bash
sudo snap revert <package>
```

Flatpak apps are refreshed with `flatpak update`.

## Summary: A Short Checklist

- Start the program in the Terminal and read the error output.
- Search for the exact error message in quotation marks.
- Check the system log with `journalctl -xe`.
- Rename the settings folder in `~/.config` to test fresh defaults.
- Update the system, then reinstall the package with apt, or revert a Snap.

If none of these steps help, report the bug to the program's developers and include the Terminal output and the relevant log lines.
