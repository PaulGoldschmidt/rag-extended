# Editing PDFs on Linux Without Adobe Acrobat

## Is there a free open source replacement for Adobe Acrobat on Linux?

Adobe does not offer Acrobat for Linux, and there is no single free program that copies every Acrobat feature. The good news: on Ubuntu and Linux Mint, a small set of free and open source tools covers nearly everything students and office users do with PDFs. Each tool has a clear job:

- Okular: view PDFs, add comments and highlights, fill in PDF forms.
- LibreOffice Draw: make small changes to the text or images inside a PDF.
- PDF Arranger: reorder, rotate, delete, split and merge pages.
- ocrmypdf with Tesseract: turn scanned pages into searchable text (OCR).

All of these programs are in the Ubuntu package sources, cost nothing and run without an account or subscription. You can install all of them at once on Ubuntu or Linux Mint:

```bash
sudo apt update
sudo apt install okular pdfarranger ocrmypdf tesseract-ocr-deu
```

LibreOffice, including Draw, is usually already installed on Ubuntu and Linux Mint.

## Viewing, annotating and filling forms with Okular on Ubuntu

Ubuntu and Linux Mint come with a simple document viewer that opens PDFs fine (on Linux Mint it is called Xreader). For anything beyond reading, Okular is the closest match to the free Acrobat Reader. Okular is developed by the KDE project, but it works well on the standard Ubuntu desktop too. Installing it with apt pulls in a few KDE libraries, which is normal.

What Okular can do with a PDF:

- Highlight, underline and strike out text.
- Add sticky notes, text boxes, stamps and freehand drawings using the annotation tools.
- Fill in interactive PDF forms, such as application forms or travel expense sheets.
- Search the text, show a table of contents and copy text out of the document.

After adding comments or form entries, use File and then Save, or Save As, so the changes are written into the PDF itself. Only then will your lecturer or colleague see them when they open the file in a different program. To make Okular the default for PDFs on Ubuntu, right-click a PDF in the file manager, choose "Open With" and pick Okular; the dialog also lets you use it for this file type from now on.

## Changing text in a PDF with LibreOffice Draw

Sometimes you need to fix a typo or replace a date in a PDF you do not have the original file for. LibreOffice Draw can open a PDF directly: right-click the file, choose "Open With" and pick LibreOffice Draw. The text is split into many small text boxes, often one per line. You can click into a box, change the words, move images or add a new text box.

Keep these limits in mind:

- Draw works best for short documents and small corrections, not for rewriting whole pages.
- Fonts that are not installed on your system get replaced, so the layout can shift slightly.
- Save your result with File and then "Export as PDF". The normal Save command stores a Draw file (.odg), not a PDF.

If the PDF came from a Word or Writer document, it is usually better to edit that original file and export a new PDF.

## Merging, splitting and reordering pages with PDF Arranger

PDF Arranger is a small, beginner friendly tool for page work. It shows every page as a thumbnail, and you rearrange them with the mouse:

- Drag pages to change their order.
- Rotate pages that were scanned sideways.
- Delete blank or unwanted pages.
- Import a second PDF to merge two files into one.
- Select some pages and export only those to split a document.

When you are done, save the result under a new name so the original stays untouched. If you prefer the terminal, the `pdfunite` command (part of poppler-utils, usually preinstalled on Ubuntu) merges files quickly:

```bash
pdfunite chapter1.pdf chapter2.pdf complete.pdf
```

## Making scanned PDFs searchable with OCR on Ubuntu

A scanned document is just a set of pictures, so you cannot search it or copy its text. OCR (optical character recognition) fixes that. On Ubuntu and Linux Mint, the tool `ocrmypdf` uses the Tesseract OCR engine to add an invisible text layer on top of the scanned images. The PDF looks the same, but you can now search and copy the text.

For a German document, install the German language data (`tesseract-ocr-deu`, see above) and run:

```bash
ocrmypdf -l deu scan.pdf scan-searchable.pdf
```

For mixed German and English text, use `-l deu+eng`. The English language data is normally installed together with Tesseract. Open the new file in Okular afterwards and try the search function to confirm that the OCR worked.
