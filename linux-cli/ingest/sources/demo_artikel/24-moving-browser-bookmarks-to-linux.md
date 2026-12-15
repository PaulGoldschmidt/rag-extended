# Moving Browser Bookmarks from Windows to Linux

## Short answer: let the browser move your bookmarks

You do not need to copy hidden profile folders to bring your bookmarks from Windows to Linux. Every major browser has its own way to take them along, and these built-in tools are the safest route. There are two common methods:

- Sync: sign in to the same browser account on Windows and on Linux, and the bookmarks appear automatically.
- Export and import: export the bookmarks on Windows as an HTML file, copy that file to Linux and import it there.

Ubuntu and Linux Mint both come with Firefox preinstalled, so Firefox is the natural target for most people who switch. If your browser on Windows runs in German, the menu entries are called "Lesezeichen exportieren" and "Lesezeichen importieren".

## Syncing bookmarks with a Mozilla account in Firefox

If you already use Firefox on Windows, syncing is the easiest way:

- On Windows, open the Firefox menu, choose to sign in and create a free Mozilla account (or log in to an existing one).
- Make sure that bookmarks are selected in the sync settings. You can also sync history, passwords, open tabs and add-ons.
- On Ubuntu or Linux Mint, start Firefox, sign in with the same Mozilla account and wait a moment.

Your bookmarks, history and saved passwords then show up on Linux without any file handling. The sync keeps running afterwards, so changes on one computer reach the other.

Tip for Chrome or Edge users: Firefox on Windows can import bookmarks and other data directly from Chrome or Edge. Install Firefox on Windows first, use its import function for data from another browser, then sign in to your Mozilla account. Everything you imported is synced to Firefox on Linux.

## Exporting bookmarks from Chrome or Edge as an HTML file

If you prefer not to create an account, export your bookmarks to a file:

- Chrome: open the bookmark manager with Ctrl+Shift+O, click the three-dot menu at the top right and choose "Export bookmarks". Chrome saves an HTML file.
- Edge: open the favorites (Edge calls bookmarks "favorites"), open the "..." menu and choose "Export favorites". Edge also saves an HTML file.
- Firefox: open the library with Ctrl+Shift+O, go to "Import and Backup" and choose "Export Bookmarks to HTML".

Copy the HTML file to a USB stick or to a cloud storage service. Ubuntu reads USB sticks formatted on Windows (FAT32, exFAT or NTFS) without extra setup, and the stick appears in the Files app.

## Importing the bookmark file into Firefox on Ubuntu

On Linux, import the HTML file into Firefox:

- Open the library with Ctrl+Shift+O.
- Choose "Import and Backup", then "Import Bookmarks from HTML".
- Select the exported file, for example in your Downloads folder or on the USB stick.

The imported bookmarks keep their folder structure. You can check that the file arrived in your Downloads folder from a terminal:

```bash
ls ~/Downloads/*.html
```

After the import you can delete the HTML file, since Firefox stores the bookmarks in its own profile.

## Passwords and encrypted browser data from Windows

Bookmarks are not secret, but saved passwords are. On Windows, browsers such as Chrome and Edge protect saved passwords with your Windows user account. If you simply copy the browser profile folder to Linux, the passwords stay encrypted and cannot be read there. Move them while you are still on Windows:

- The simplest option is sync, as described above, or importing Chrome or Edge data into Firefox on Windows before you switch.
- Alternatively, the password manager in Chrome or Edge can export passwords as a CSV file, and Firefox on Linux can import such a file in its passwords page.

A CSV password file is plain, unencrypted text. Keep it only as long as needed, then delete it and empty the trash, also on the USB stick.

## Keeping Chrome or Edge on Linux

You can also keep your old browser. Google Chrome and Microsoft Edge are both available for Linux as installable packages from their makers. After you sign in with your Google or Microsoft account and turn on sync, your bookmarks return as on any new computer. On Ubuntu, the open source Chromium browser is available as a Snap:

```bash
sudo snap install chromium
```

On Linux Mint, Snap is disabled by default, so install browsers through the Software Manager instead.
