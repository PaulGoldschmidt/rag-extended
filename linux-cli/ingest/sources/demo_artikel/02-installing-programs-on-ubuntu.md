# Installing Programs on Ubuntu Without a Windows Setup File

## Why Ubuntu software does not come as a setup file

On Windows you usually search the web for a program, download an installer and click through a setup wizard. On Ubuntu this habit leads nowhere: Windows installer files do not run on Linux, and most Linux programs are not offered as a single download at all. Instead, Ubuntu uses a package manager. Programs are packed into packages and stored in central, trusted software sources called repositories. You tell the package manager which program you want, and it downloads, verifies and installs it for you, including everything the program needs to run.

This has two big advantages for beginners:

- You get software from a source that Ubuntu trusts, not from a random website.
- Installed programs are updated together with the rest of the system, so there is no need for each program to run its own updater.

## Installing a program with the App Center on Ubuntu

The easiest way to install software on Ubuntu desktop is the App Center, the graphical software store that comes preinstalled. It works much like an app store on a phone:

- Open the App Center from the dock or the app grid.
- Type the program name into the search field, for example "VLC" or "GIMP".
- Open the result and click the Install button.
- Enter your password when asked. Ubuntu requires this for every system change.

After that the program appears in the app grid. You can remove it again from the same page in the App Center. The App Center is built around Snap packages, a format from Canonical, the company behind Ubuntu. Updates for these packages arrive automatically in the background.

On Linux Mint the equivalent tool is called Software Manager. It looks different but works the same way: search, click Install, enter your password.

## Installing a program with apt in the Ubuntu terminal

Many guides for Ubuntu show terminal commands instead of screenshots. The tool behind them is apt, the classic package manager of Ubuntu, Debian and Linux Mint. A typical installation takes two commands:

```bash
sudo apt update
sudo apt install vlc
```

The first command refreshes the list of available packages. The second one installs the package named `vlc`. The word `sudo` runs the command with administrator rights, so you will be asked for your password. Before apt changes anything, it shows what it will install and asks for confirmation.

If you do not know the exact package name, you can search for it and look at the details first:

```bash
apt search image editor
apt show gimp
```

Removing a program works just as simply:

```bash
sudo apt remove vlc
```

To bring all apt packages up to date at once, run `sudo apt update` followed by `sudo apt upgrade`. The graphical Software Updater on Ubuntu does the same thing for you.

## Snap and Flatpak packages on Ubuntu and Linux Mint

Besides apt, some programs are distributed as Snap or Flatpak packages. Both formats bundle the program with its dependencies and run it in a sandbox, separated from the rest of the system. They are often used for newer versions of popular desktop programs.

On Ubuntu, Snap is ready to use. The App Center installs Snaps with a click, and the terminal works too:

```bash
snap find spotify
sudo snap install spotify
```

Flatpak is not set up on Ubuntu by default and has to be added first. On Linux Mint it is the other way round: Flatpak and its main app catalogue are already configured and appear in the Software Manager, while Snap is disabled by default. Beginners can simply use whatever the graphical store offers.

## Downloaded .deb files on Ubuntu: the exception, not the rule

Some vendors offer their program as a `.deb` file on their own website. This is the Ubuntu package format, so it can be installed. Use apt for it, because apt also fetches any missing dependencies:

```bash
sudo apt install ./program-name.deb
```

The `./` in front of the file name tells apt that you mean a local file in the current folder, not a package from the repositories.

Keep this as an exception. A manually downloaded package is usually not updated through the normal system updates, unless the vendor also adds its own repository. You would have to download new versions yourself, which is easy to forget and can leave security holes open. Only use `.deb` files from the official website of the project. Before downloading anything, check the App Center and apt first: in most cases the program, or a good alternative, is already available there.
