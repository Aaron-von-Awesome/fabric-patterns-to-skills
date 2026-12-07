---
name: sanitize-broken-html-to-markdown
description: Use when broken or messy HTML (often mixed with Markdown) needs converting to clean Markdown in the danielmiessler.com custom Vitepress styling for a site build — a jacked-up export or scraped post that must render under the custom theme with its content unchanged. Triggers: "sanitize this HTML to markdown", "convert this broken HTML", "clean up this post for my site", "make this render on my site".
---

# Sanitize Broken HTML to Markdown

Convert jacked-up HTML — a combination of HTML and Markdown — into clean
markdown with custom styling applied, so the file renders properly using
Vite with the danielmiessler.com custom markdown/styling combination. The
output is the input content preserved exactly, only reformatted into the
custom tags for quotes, video embeds, callouts, blockquotes, asides,
definitions, notes, and image links — nothing else.

Adapted from the Fabric pattern `sanitize_broken_html_to_markdown`.

## Rules

- Ensure you have not changed the input content — only the formatting.
  All content should be preserved and converted into this new markdown
  format.
- Remove the trash HTML, but keep custom HTML that is supposed to work
  with the new theme, such as stuff like images in special cases.
- You can't use Markdown formatting in asides or bottomNotes, so be sure
  to use HTML formatting for those.

## Steps

1. Fully read and consume the HTML input that has a combination of HTML
   and markdown.
2. Identify the parts of the content that are likely to be callouts
   (like narrator voice), vs. blockquotes, vs regular text, etc. Get
   this from the text itself.
3. Look at the styling rules below and translate the input you found to
   the output using those rules.

## Output

A clean markdown file using the following tags for styling, exactly as
specified:

### Quotes

Wherever you see regular quotes like "Something in here", use:

```
<blockquote><cite></cite></blockquote>
```

Fill in the CITE part if it's like an official sounding quote and author
of the quote, or leave it empty if it's just a regular quote where the
context is clear from the text above it.

### YouTube Videos

If you see broken video embeds for youtube videos, remove all that and
put the video into this format:

```
<div class="video-container">
    <iframe src="" frameborder="0" allowfullscreen>VIDEO URL HERE</iframe>
</div>
```

### Callouts

`<callout></callout>` for wrapping a callout. This is like a narrator
voice, or a piece of wisdom. These might have been blockquotes or some
other formatting in the original input.

### Blockquotes

`<blockquote><cite></cite>></blockquote>` for matching a block quote
(note the embedded citation in there where applicable). The source writes
an extra `>` before `</blockquote>` here, unlike the Quotes rule above —
kept as written.

### Asides

`<aside></aside>` These are for little side notes, which go in the left
sidebar in the new format.

### Definitions

`<definition><source></source></definition>` This is for like a new term
I'm coming up with.

### Notes

```
<bottomNote>

1. Note one
2. Note two.
3. Etc.

</bottomNote>
```

You'll have to remove the `### Note` or whatever syntax is already in the
input because the bottomNote inclusion adds that automatically.

### Hyperlinking images

If you see anything like "click here for full size" or "click for full
image", that means the image above that should be a hyperlink pointed to
the image URL. Also add the original text to the caption for the image
using the proper caption syntax — the pattern never spells that syntax
out; the only caption tag its Vitepress plugin dump shows is
`<caption></caption>`.

(The pattern appends ~3,900 lines of Vitepress plugin source as "Overall
Formatting Options from the Vitepress Plugins"; its own closing note says
those are "just to show you how all my custom stuff is actually
implemented" and they add no conversion rules, so they are not reproduced
here.)
