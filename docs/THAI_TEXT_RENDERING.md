# Prevent Thai vowels and tone marks from being clipped

> **Repository note:** This project contains font files, installers, and documentation; it does not contain the button or text-rendering code described in the reported issue. The guidance below is a safe integration pattern, not a patch to that missing renderer. No font binaries are modified here.

## Why it happens

Thai vowels and tone marks combine with base characters and can extend above or below the nominal line box. A text renderer may shape the glyphs correctly but still clip their ink when a fixed-height button, tight line-height, ancestor clip, or canvas drawing rectangle is too small. A font's metrics can contribute, but clipping alone does not prove the font is defective.

Check the whole layout chain for:

- fixed `height` or `line-height: 1` based only on `font-size`;
- `overflow: hidden`, `clip-path`, or a clip rectangle applied to the text itself;
- a baseline offset or vertical transform that moves the marks outside the box;
- a canvas whose backing size was changed without reapplying its drawing state, or whose clip/bounds omit the marks;
- measuring with a fallback font before the intended font has loaded.

Prefer fixing the renderer/layout bounds. Do not delete Thai marks, shift individual characters, or rewrite a font's vertical metrics to hide a clipping bug.

## Web UI / buttons

Use a line box with some vertical room, avoid a hard fixed height where possible, and make sure clipping ancestors do not crop the label. Treat the values below as a starting point; verify them with the actual font, size, browser, and button dimensions.

```css
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 2.75rem;
  padding: 0.35em 0.85em;
  line-height: 1.45;
  overflow: visible;
}

.button__label {
  display: block;
  line-height: 1.45;
  padding-block: 0.08em;
}
```

If rounded-corner styling needs `overflow: hidden`, put that clipping on a background/decorative layer rather than on the text. Check every ancestor, not just the button. For web use, confirm the selected font's embedding rights first; see [`LICENSES.md`](../LICENSES.md). The collection includes TH Chakra Petch faces, but their presence in the repository is not a grant of web-embedding rights.

## Canvas drawing

For canvas, load the intended font before measuring, size the canvas from the measured ink bounds plus padding, then reapply state after setting `canvas.width` or `canvas.height` (either assignment resets the context). `actualBoundingBoxAscent` and `actualBoundingBoxDescent` are useful when available; keep a small safety margin and test on target browsers.

```js
async function drawThaiLabel(canvas, text, family = "YourThaiFont", fontSize = 18) {
  const dpr = window.devicePixelRatio || 1;
  const font = `${fontSize}px "${family}"`;

  await document.fonts.load(font, text);

  const measureContext = canvas.getContext("2d");
  measureContext.font = font;
  const metrics = measureContext.measureText(text);
  const padding = Math.ceil(fontSize * 0.25);
  const ascent = Math.ceil(Math.max(
    metrics.actualBoundingBoxAscent || 0,
    fontSize * 1.15
  ));
  const descent = Math.ceil(Math.max(
    metrics.actualBoundingBoxDescent || 0,
    fontSize * 0.45
  ));
  const cssWidth = Math.ceil(metrics.width + padding * 2);
  const cssHeight = ascent + descent + padding * 2;

  canvas.style.width = `${cssWidth}px`;
  canvas.style.height = `${cssHeight}px`;
  canvas.width = Math.ceil(cssWidth * dpr);
  canvas.height = Math.ceil(cssHeight * dpr);

  const context = canvas.getContext("2d");
  context.setTransform(dpr, 0, 0, dpr, 0, 0);
  context.font = font; // canvas resizing reset the context state
  context.textBaseline = "alphabetic";
  context.fillText(text, padding, padding + ascent);
}
```

Use your renderer's own shaping/layout metrics if available. If a canvas is clipped by its parent, increasing its backing bitmap alone will not fix the parent's clip rectangle.

## Regression check

Test a string that exercises upper vowels, lower vowels, and tone marks—not only plain Thai consonants. For example:

```text
ปุ่ม Apply · กิ กี กึ กื กุ กู · ก่ ก้ ก๊ ก๋ · น้ำผึ้ง
```

Check regular and bold weights, the smallest supported text size, multiple device-pixel ratios, and the actual button/ancestor clipping. Confirm every mark remains visible at the top and bottom. Recheck after changing the font, renderer, line-height, or button dimensions.

## To fix the reported UI directly

The source code for the renderer is not present in this repository. To patch the actual button, provide the text-drawing/layout function (and identify the UI framework or renderer) so its baseline, measured bounds, and clipping rectangle can be corrected and regression-tested in context.
