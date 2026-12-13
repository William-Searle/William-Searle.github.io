---
title: "Post template: what a Markdown post can do"
description: "Copy this folder to start a new post. Shows maths, code, call-outs, figures, video and citations."
date: 2026-12-01
categories: [meta]
draft: false        # set to true to hide a post while you write it
---

Copy this folder, rename it (e.g. `posts/2027-01-ising-and-markets/`) and edit `index.md`.
Everything below is plain Markdown, the same format Jupyter uses in its text cells.

## Maths

Inline $\sigma\sqrt{T}$, and display equations:

$$
dS_t = \mu S_t\,dt + \sigma S_t\,dW_t
\qquad\Longrightarrow\qquad
S_T = S_0 \exp\!\Big[\big(\mu - \tfrac{1}{2}\sigma^2\big)T + \sigma W_T\Big].
$$

## Code (shown, not run)

```python
import numpy as np
rng = np.random.default_rng(42)
paths = np.cumsum(rng.normal(size=(1000, 252)), axis=1)
```

## Call-outs

::: {.callout-note}
## Physics ↔ finance
The Black–Scholes equation becomes the heat equation after a change of variables.
:::

## Figures and video

Put image or video files in the post's folder:

```markdown
![Caption](figure.png){width=80%}
{{{< video clip.mp4 >}}}
{{{< video https://www.youtube.com/watch?v=VIDEO_ID >}}}
```

## Footnotes

Black and Scholes published in 1973.[^bs]

[^bs]: F. Black and M. Scholes, *J. Political Economy* **81**, 637 (1973).
