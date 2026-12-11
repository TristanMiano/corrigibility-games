# Building the expository paper

[Read the manuscript in Markdown](corrigibility-games.md) or [open the typeset PDF](../output/pdf/corrigibility-games.pdf). Both editions contain the same chapters, worked examples, figures, appendices and bibliography.

The [revision report](revision-report.md) records which findings were strengthened, the evidence for those decisions, and the remaining limits of the exposition.

The Markdown is the editable manuscript. The build regenerates the three analytical figures, converts the text and equations with Pandoc, and typesets the result with Typst. The PDF has a linked contents page, chapter and section bookmarks, and links to the cited repository material at the revision covered by the paper.

The build was tested with Python 3.13. From the repository root, run

```shell
python -m pip install -r paper/requirements.txt
python paper/build.py
```

The requirements include a bundled Pandoc executable. A Pandoc installation on the system path takes precedence. The reproducible edition uses the versions listed here, the fonts bundled with Typst and the historical research revision `6da67a1`. The bibliography links out to primary sources. The build itself reads the local manuscript and figures and can run offline once its dependencies are installed.
