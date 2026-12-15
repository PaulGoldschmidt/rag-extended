# Switching from Windows to Linux Without Losing Your Data

Switching from Windows to Linux does not have to put your files at risk. The safe path: make a backup, create a bootable USB stick, test Linux in live mode, install it, then restore your data. The examples use Ubuntu desktop, and Linux Mint works the same way unless noted.

## Step 1: Make a Full Backup Before Switching to Linux

One wrong click in the partitioning step can erase Windows, so a backup is not optional, even if you plan a dual boot setup.

Copy at least these items from Windows to an external drive or a cloud storage service:

- Documents, Pictures, Music, Videos, Desktop and Downloads from your user folder
- Browser bookmarks and passwords (export them, or turn on the browser's sync feature)
- Mail archives and contacts, for example from Thunderbird or Outlook
- License keys, save games and project folders that live outside your user folder
- Your BitLocker recovery key, if your Windows drive is encrypted

Ubuntu reads drives formatted with NTFS or exFAT, so a typical Windows backup drive works. Open a few files from the backup drive to confirm the copy is complete.

## Step 2: Create a Bootable USB Stick for Ubuntu

Download the ISO image of the current LTS release of Ubuntu (or Linux Mint) from the official website. You need a USB stick with at least 8 GB, and everything on it will be erased.

On Windows, write the ISO to the stick with one of these tools:

- Rufus: small and fast, select the ISO and the stick, then start
- balenaEtcher: very simple, and it verifies the written data at the end

Copying the ISO onto the stick like a normal file does not work, the tool has to write the image so the stick becomes bootable.

## Step 3: Test Linux in Live Mode Before Installing

Plug in the USB stick and restart. Most computers open a boot menu with a key such as F12, F11, F10 or Esc right after switching on, depending on the manufacturer. Alternatively, open the Windows settings, go to Recovery, choose Advanced startup and pick the USB device.

Ubuntu and Linux Mint both start with Secure Boot enabled, so you normally do not need to change any firmware settings. If Windows uses BitLocker, keep the recovery key at hand, because a changed boot order can make Windows ask for it.

On Ubuntu, choose to try Ubuntu without installing. Linux Mint starts the live session automatically. Live mode writes nothing to your hard drive, so use it to check:

- Wi-Fi and Ethernet
- Sound and microphone
- Display resolution and external monitors
- Touchpad, keyboard layout and webcam

A terminal in the live session shows which disks Linux can see:

```bash
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINT
```

## Step 4: Choose Dual Boot or a Clean Installation of Ubuntu

Start the installer from the live desktop. At the installation type step you decide what happens to Windows:

- Install alongside Windows (dual boot): the installer shrinks the Windows partition and places Ubuntu next to it. A boot menu (GRUB) then lets you pick the system at every start. Your Windows files stay where they are, but the backup from step 1 remains your safety net.
- Erase disk and install Ubuntu: Windows and every file on that disk are deleted. Choose this only when your backup is complete and tested.

Before a dual boot installation, make sure Windows has enough free space and turn off Fast Startup in the Windows power options. Otherwise Linux can only mount the Windows partition read-only. On Linux Mint the installer offers the same choices with slightly different wording.

## Step 5: Restore Your Data and Programs on Ubuntu

After the first login, plug in the backup drive. Ubuntu mounts it automatically below /media/ followed by your user name. Copy your folders back with the file manager, or use rsync in the terminal:

```bash
rsync -a --progress /media/$USER/Backup/Documents/ ~/Documents/
```

Replace "Backup" with the name of your drive.

In a dual boot setup you can also read files straight from the Windows partition: in the Ubuntu file manager, open "Other Locations" and click the Windows drive.

Many programs are already there. Firefox comes with Ubuntu, and Linux Mint also ships LibreOffice and Thunderbird. On Ubuntu, depending on the software selection you chose in the installer, you can add missing programs with the App Center or with apt:

```bash
sudo apt update
sudo apt install libreoffice thunderbird
```

Finally, import your bookmarks into Firefox, set up your mail account in Thunderbird and check that important files open. Keep the backup drive untouched for a few weeks until you are sure everything arrived.
