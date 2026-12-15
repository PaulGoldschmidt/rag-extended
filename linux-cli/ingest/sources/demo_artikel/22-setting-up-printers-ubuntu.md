# How to Set Up a Printer on Ubuntu

On Windows you often download a driver package from the manufacturer before a printer works. On Ubuntu this step is usually not needed. Most current printers are detected and set up automatically, and the few exceptions can be handled with a couple of tools. This guide is for beginners coming from Windows.

## How Printing Works on Ubuntu: CUPS and Driverless Printing

Every print job on Ubuntu goes through CUPS (Common Unix Printing System), the printing service that runs in the background. You rarely see it directly, but the printer settings, the print dialog in every application and the terminal commands all talk to CUPS.

Most printers sold in recent years support IPP Everywhere (also known as driverless printing). With this standard, the printer tells the computer itself which paper sizes, colour modes and options it supports, so no separate driver has to be installed. This works over the network and also over USB on printers that support it.

## Adding a Printer in the Ubuntu Settings

The normal way to install a printer on Ubuntu takes only a few steps:

- Switch the printer on and either connect it with a USB cable or connect it to the same Wi-Fi network as your computer.
- Open the Settings app and choose the Printers section.
- Click "Add Printer". Ubuntu searches the USB ports and the local network and lists every printer it finds.
- Select your printer and confirm. Ubuntu picks a suitable driver through CUPS, in most cases the driverless IPP Everywhere mode.
- Open the options of the new printer and print a test page.

USB printers are often added automatically as soon as you plug them in, so check the Printers section first before adding anything.

### Adding a Printer on Linux Mint

Linux Mint does not use the Ubuntu Settings app. Open the menu, search for "Printers" and use the "Add" button there. The tool looks different, but it also uses CUPS in the background and finds network and USB printers the same way.

## Using the CUPS Web Interface on Ubuntu When the Printer Is Not Found

If a printer does not show up in the Settings, CUPS offers its own web interface for manual setup. Open a web browser on the same computer and type `localhost:631` into the address bar. This page is only served by your own computer, nothing is sent to the internet.

- Go to "Administration" and choose "Add Printer".
- Log in with your own Ubuntu user name and password when asked.
- Pick the printer from the list, or enter its network address manually if you know it (often shown on the printer display or a printed network report).
- Choose a driver: for modern printers, prefer the "IPP Everywhere" or "driverless" entry. Otherwise pick your manufacturer and the closest model.

## Older Printers on Ubuntu: hplip and Manufacturer Drivers

Some older models do not support driverless printing and need a real driver.

For HP printers, the hplip package provides drivers and a setup tool. It is often installed on Ubuntu already. If not, install it and start the setup in the terminal:

```bash
sudo apt install hplip
hp-setup -i
```

`hp-setup -i` walks you through the setup step by step in the terminal. If you prefer a graphical tool, install the `hplip-gui` package as well.

Other manufacturers such as Brother, Canon or Epson sometimes offer a Linux driver as a .deb package on their support pages. Download the package for your model and install it with apt, using the path to the downloaded file:

```bash
sudo apt install ./Downloads/printer-driver-name.deb
```

Replace the file name with the real one. Only use packages from the official manufacturer website.

## Troubleshooting Printer Problems on Ubuntu

If the printer still does not work, these checks help to narrow down the problem on Ubuntu:

```bash
systemctl status cups
lpstat -p -d
lsusb
```

- `systemctl status cups` shows whether the CUPS service is running. It should say "active (running)".
- `lpstat -p -d` lists all installed printers and the default printer.
- `lsusb` lists connected USB devices. If your USB printer does not appear here, try another cable or port.

For network printers, make sure the computer and the printer are really in the same network. Guest Wi-Fi and many university networks isolate devices from each other, so the computer cannot see the printer. In that case, connect the printer with USB or use a home network. Restarting the printer after it has joined the Wi-Fi also helps it announce itself again.
