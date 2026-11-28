# hattiebirch.com — how to change words on the site

You can fix words yourself, right here on GitHub. The live site updates about a minute after you save.

## Which file is which page
| Page | File |
|---|---|
| Home | `index.html` |
| The Books | `books.html` |
| Free Book | `free-book.html` |
| About | `about.html` |
| Contact | `contact.html` |
| Privacy | `privacy.html` |

## To change some words
1. Click the file name in the list above the README (for example `about.html`).
2. Click the **pencil icon** (top right of the file, "Edit this file").
3. Press **Ctrl+F** (Cmd+F on a Mac) and type a few words you want to change. They'll be highlighted.
4. Change **only the words between the angle brackets** — the text between a `>` and the next `<`.
   - Example: `<p>Raised in a small Vermont town</p>` → change *Raised in a small Vermont town*, leave `<p>` and `</p>` alone.
5. Click the green **Commit changes...** button, then **Commit changes** again. Done.
6. Wait a minute, then refresh hattiebirch.com.

## Rules that keep the site safe
- Don't delete or change anything with `<` `>`, quote marks inside tags, or `class=` / `href=`.
- For an apostrophe, a normal ' is fine. For an ampersand, type `&amp;` (not a bare &).
- The banner at the very top, the menu and the footer appear on **every** page. If you change them, change them in each file (or ask Claude to do it in one go).
- Made a mistake? Open the file, click **History**, and you can see every change and copy back the old text. Nothing is ever lost.

## For Claude
These HTML files are the master copy. The old page generator in `_src/` is retired — don't run it; it would overwrite the author's edits. Always `git pull` before changing anything, and edit the HTML directly.
