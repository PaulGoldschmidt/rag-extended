# Open Source Alternatives to Microsoft Office, Photoshop and Outlook

## How to judge an open source alternative on Linux

When you move from Windows to Linux, most of your familiar programs have a free and open source counterpart. A good replacement is not just "something similar". Check these points before you commit to one:

- File formats: can it open and save the files you exchange with others (for example .docx, .xlsx, .pptx or .psd)?
- Active development: does the project publish regular updates and have an active community that answers questions?
- Cross-platform: does it also run on Windows and macOS? Then you can try it on your old system before switching.
- Task fit: does it cover the features you really use, not every feature the commercial program has?

A practical tip: install the alternative on Windows first and use it for a week. If it works for your daily tasks, the switch to Linux becomes much easier.

## Replacing Microsoft Office with LibreOffice or OnlyOffice

LibreOffice is the most common Office replacement on Linux. It bundles several programs:

- Writer for text documents (instead of Word)
- Calc for spreadsheets (instead of Excel)
- Impress for presentations (instead of PowerPoint)

LibreOffice opens and saves .docx, .xlsx and .pptx files and can export directly to PDF. Its native format is OpenDocument (.odt, .ods, .odp). Keep the limits in mind: Office macros written in VBA do not run, Power Query and Power Pivot are missing in Calc, and complex templates or slide animations can look slightly different.

If layout fidelity with Word files matters most to you, try OnlyOffice Desktop Editors. Its interface and document rendering are very close to Microsoft Office, although it offers fewer features overall than LibreOffice.

## Replacing Adobe Photoshop with GIMP or Krita

For photo editing and retouching, GIMP is the classic choice. It works with layers, masks, selections and filters, and it can import Photoshop .psd files. Smart Objects from Photoshop are not supported, and a few Photoshop filters have no direct equivalent. GIMP saves its own work in the .xcf format and exports to PNG, JPEG, TIFF and PDF.

If you mainly draw or paint digitally (for example with a graphics tablet), Krita is often the better fit. It has excellent brushes and can both read and write .psd files. For pure photo retouching, GIMP usually remains the stronger tool.

## Replacing Microsoft Outlook with Thunderbird

Mozilla Thunderbird handles email, calendars and contacts in one program. Standard accounts using IMAP or POP3 work out of the box, and Thunderbird can import and export common formats such as .eml, .mbox, .ics (calendar) and .vcf (contacts).

Microsoft Exchange and Microsoft 365 accounts need some extra work. For mail, IMAP access is often enough if your university or company allows it. To sync Exchange calendars and contacts, install the add-ons TbSync and Provider for Exchange ActiveSync from within Thunderbird's add-on manager.

On a GNOME desktop such as Ubuntu, Evolution is an alternative. With the extra package evolution-ews it can connect to Exchange directly.

## Installing these programs on Ubuntu and Linux Mint

All programs mentioned here are free of charge and run on Linux, Windows and macOS (except Evolution, which is Linux only). On Ubuntu, you can install them through the App Center or with apt in the terminal:

```bash
sudo apt update
sudo apt install libreoffice gimp krita thunderbird
```

Depending on your installation choices, LibreOffice and Thunderbird may already be present on Ubuntu. On recent Ubuntu releases, Thunderbird is delivered as a Snap, so the apt package simply installs the Snap version for you. OnlyOffice is not in the Ubuntu archive, but you can find it as a Snap in the App Center.

On Linux Mint, LibreOffice and Thunderbird are installed by default. Mint disables Snap out of the box, so use the Software Manager instead, which offers both regular packages and Flatpak versions. OnlyOffice is available there as a Flatpak.

To install Evolution with Exchange support on Ubuntu:

```bash
sudo apt install evolution evolution-ews
```
