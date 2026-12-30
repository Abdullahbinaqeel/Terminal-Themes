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
3. Draw the background as SVG in `art1.py` or `art2.py`, as a function with the theme's name.
4. Add a short description and a group in `build.py`.
5. Draw and build it:

```powershell
cd source
python render.py art my-theme
python build.py my-theme
.\check.ps1 my-theme
```

`check.ps1` makes sure no row is ever wider than the window.

The themes on pure black are made from `noir.py` (colours) and `noir1.py` to `noir3.py` (drawings). The four flower themes were made by hand: edit those in `themes\` directly. Their pictures come from `source\flowers\`.

To add it to the gallery and the README, save a screenshot as `screenshots\my-theme.webp`, add the name to the list in `gallery.py`, and run `python gallery.py`.

## What makes a good one

- Its own layout, not another theme with new colours.
- Calm where the text is: the left side and the bottom.
- Text easy to read everywhere.
- No glow, shine or moving parts.
