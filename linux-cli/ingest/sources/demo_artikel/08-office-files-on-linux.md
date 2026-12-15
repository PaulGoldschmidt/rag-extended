# Using Word, Excel and PowerPoint Files on Linux

## Short answer: your Office files keep working on Linux

Yes, you can keep using your existing Microsoft Office files after switching from Windows to Linux. The free office suite LibreOffice opens, edits and saves the common Microsoft formats directly: .docx for Word documents, .xlsx for Excel spreadsheets and .pptx for PowerPoint presentations. Older files in .doc, .xls and .ppt format open as well. You do not have to convert anything first, and people who use Microsoft Office can open the files you send back.

LibreOffice consists of several programs that match the Office apps you already know:

- LibreOffice Writer for Word documents (.docx)
- LibreOffice Calc for Excel spreadsheets (.xlsx)
- LibreOffice Impress for PowerPoint presentations (.pptx)

For everyday documents such as letters, homework, lab reports, tables and simple slide decks, this works without noticeable problems.

## Installing LibreOffice on Ubuntu and Linux Mint

Linux Mint ships LibreOffice by default. On Ubuntu desktop, whether it is already installed depends on the options you picked during setup (the extended selection includes it). If it is missing, install it from the App Center or with apt in a terminal:

```bash
sudo apt update
sudo apt install libreoffice
```

Afterwards, double-clicking a .docx, .xlsx or .pptx file in the file manager opens it in the matching LibreOffice program.

## Known limitations of LibreOffice with Microsoft formats

Compatibility is very good, but not perfect. Keep these limits in mind before you rely on LibreOffice for important files:

- Macros written in VBA (Visual Basic for Applications) do not run, or run only partly. Word documents and Excel workbooks that depend on macros still need Microsoft Office.
- Demanding layouts can shift slightly. Elaborate templates, text boxes and embedded charts may look a little different, for example a page break that moves.
- Excel features such as Power Query and Power Pivot are not supported in Calc.
- Complex animations and slide transitions in PowerPoint files can look different in Impress.

For files that must look exactly right, such as a thesis template from your department or a form you have to submit, check the result before sending it. If the recipient only needs to read the file, use the PDF export in the File menu so the layout is fixed.

## Fonts on Ubuntu: the most common cause of layout changes

Many layout differences are caused by missing fonts, not by the file format itself. Documents created on Windows often use Calibri, Cambria, Arial or Times New Roman. The free fonts Carlito and Caladea have the same character widths as Calibri and Cambria, so lines and page breaks stay in place. If LibreOffice shows a substitute font and the text flows differently, install them:

```bash
sudo apt install fonts-crosextra-carlito fonts-crosextra-caladea
```

For Arial, Times New Roman and other classic Microsoft fonts, Ubuntu offers a package from its multiverse repository. It downloads the fonts and asks you to accept the Microsoft license during installation:

```bash
sudo apt install ttf-mscorefonts-installer
```

## Keeping .docx and .xlsx as the default save format

The native format of LibreOffice is OpenDocument (.odt, .ods, .odp). When you save a .docx file, LibreOffice asks whether to keep the current format or switch to OpenDocument. If you exchange files with Microsoft Office users, keep the Microsoft format.

To make .docx, .xlsx and .pptx the default for new files as well, open Tools > Options > Load/Save > General and set "Always save as" for each document type. This avoids a confusing mix of formats in shared folders.

LibreOffice can also convert files from the terminal, which is handy for many files at once. This example turns a Word document into a PDF in the same folder:

```bash
libreoffice --headless --convert-to pdf report.docx
```

## OnlyOffice and other options on Linux

OnlyOffice Desktop Editors is a second free office suite for Linux. Its interface resembles Microsoft Office, and it reproduces the Microsoft layout very closely, which helps with documents that shift in LibreOffice. In exchange, it offers fewer features than LibreOffice. On Ubuntu you can find it in the App Center; on Linux Mint the Software Manager offers it as a Flatpak.

If your university gives you a Microsoft 365 account, the web versions of Word, Excel and PowerPoint also run in a Linux browser such as Firefox. That is a practical fallback for the occasional file that needs exact Microsoft rendering.
