# Make a theme

## The quick way

1. Switch to the theme closest to what you want: `theme use lily`
2. Change colours, font or background in the Windows Terminal settings.
3. Keep it: `theme save my-lily`

It keeps the prompt and readings of the theme you started from.

## A new theme from scratch

You need Python 3.12 with `pillow` and `numpy`, and Google Chrome for drawing backgrounds. Everything is in `source\`.

1. Add the colours to `palettes.py`.
2. Add the readings, the prompt and the Claude Code bar to `layouts.py`.
3. Draw the background as SVG in `art1.py`, `art2.py` or `art3.py`, as a function with the theme's name.
4. Add a short description and a group in `build.py`.
5. Draw and build it:

```powershell
cd source
python render.py art my-theme
python build.py my-theme
.\check.ps1 my-theme
```

`build.py` also cuts the pictures for VS Code out of your background. Which part it takes is set in `small.py`. `check.ps1` makes sure every file is there and no row is ever wider than the window.

The themes on pure black are made from `noir.py` (colours) and `noir1.py` to `noir4.py` (drawings). The four flower themes were made by hand: edit those in `themes\` directly. Their pictures come from `source\flowers\`.

To add it to the gallery and the README, save a screenshot as `screenshots\my-theme.webp`, add the name to the list in `gallery.py`, and run `python gallery.py`.

## What makes a good one

- Its own layout, not another theme with new colours.
- Calm where the text is: the left side and the bottom.
- Text easy to read everywhere.
- No glow, shine or moving parts. `station` and `cassette` are the exception: with `turns=True` in `layouts.py` a theme may move for half a second when the git branch changes.
