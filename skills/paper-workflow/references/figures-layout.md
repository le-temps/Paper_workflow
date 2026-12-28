# Scientific figures, typesetting and visual checks

When the user asks “Is there a problem with this figure?” or “这张图有问题吗？”, inspect the actual output first. Report where each issue occurs and how it affects interpretation. For a redraw, establish which scientific details must stay fixed, which visual changes are allowed and which editable source the author wants to use. Work within the requested scope and follow the journal's and editor's instructions for this round.

## Identify the claim each figure supports

1. Locate the sentence that cites the figure. Frame the judgment the reader must make as a single question. For each panel, record the original data or asset, analysis version, inclusion and exclusion criteria, units, transformations, sample size, comparator and caption. If sources are missing, identically named versions differ or the text contradicts the figure, explain the consequence and ask the author to resolve it.
2. Choose the display for the comparison readers need to make. Sketch the reading order, axes and legend first. If the user requests a design proposal before production, provide the proposal and wait for approval before drawing the figure. Reference figures can inform the layout. Preserve the study's actual content, attribution and licensing boundaries.
3. Design at the intended column width. Check the [journal's instructions](journal.md) for permitted widths, type sizes, output formats, color mode, pixel density and separate figure files. If the target is undecided, identify any trial dimensions as provisional.

| Reader's question | Display and arrangement | Evidence to verify |
|---|---|---|
| Which conditions differ, and by how much? | Use a sorted dot plot or plot differences with intervals. Preserve pairings. Group or facet hierarchical data. | Identify the reference, direction of subtraction, independent units and interval type. The null line is 0 for differences and 1 for ratios. Use a direct comparison between groups. Overlap or separation of error bars alone is insufficient. |
| How does the outcome change with time, dose or condition? | Preserve actual horizontal spacing. Distinguish observations from fitted lines and break lines across long gaps in observations. | Separate measured, interpolated and predicted values. Check denominators at each position, censoring, smoothing windows and sources of uncertainty. |
| Are the distributions similar? Are there exceptions? | Show independent observations for small samples, with slight jitter for overlap. Define box or density plots and retain information about outliers. | Check group sizes, whisker definitions, kernel bandwidth and bounds. Repeated measurements do not increase the number of independent subjects. |
| Do two measurements agree? | Show associations with a scatterplot and uncertainty. Assess interchangeability separately with paired differences and an appropriate agreement analysis. | Use an identity line only for commensurate quantities in matching units. Check axis assignments and ranges. High correlation alone cannot establish agreement. |
| Where is the evidence in a map or image? | Align the subject, crop and scale. Include units, color bars and a distinct code for missing data on quantitative maps. | Use ordered lightness for sequential values, a meaningful center for signed deviations and distinct colors for categories. For absolute comparisons, use a common range and disclose clipping. |
| How does the method work? | Connect inputs, key transformations, constraints and outputs by dependency. Separate training and inference paths. | For every arrow, verify input availability at that stage, direction, dimensions and equations. Identify which intermediate quantity each constraint governs. Process order alone cannot establish causation. |

Choose a table when readers need exact values more than trends. Put units in headers and define error measures and denominators in table notes. Match decimal places to precision. Explain sorting, boldface and color. A numerically best value does not imply statistical significance.

## Build an editable figure from the evidence

- **Statistical plots.** Retain the data table and reproducible plotting steps. Fix method order, units, conversions, random sampling and axis direction. Start bars at zero when length encodes value. A dot plot can show small differences more clearly. Label logarithmic ticks and explain the treatment of nonpositive values. Keep extreme points. Cross-check the plot against both extremes in the table, an intermediate value and a counterexample. Verify every comparison that supports a major conclusion.
- **Qualitative examples and measurement images.** Preserve unchanged originals, sample IDs and processing records. Use consistent coordinates, time points and display rules across comparison panels. If cropping, rotation, splicing, denoising, exposure adjustments or annotations could affect interpretation, first check permissions and editorial rules. Disclose the operations and keep boundaries visible. Derive scale bars from spatial calibration and resizing. When selecting a brighter or clearer example, apply defensible selection criteria and update all linked panels, measurements and captions. Never replace measured pixels with synthetic or painted content.
- **Diagrams and schematics.** Work in the author's chosen PowerPoint, vector drawing, diagramming or code source. Photographs can remain individual images. Keep text, axes, markers, shapes, arrows and equations individually selectable wherever possible. Snap connectors to the correct endpoints, group related elements and lock photo aspect ratios. Reopen the file, select text and move a node to test its connectors. A flat image pasted into a slide does not qualify as an editable reconstruction.
- **When only an export is available.** Improve the layout or organize labels within the granted permissions. Leave unsupported details unresolved. If values must be read from the image, document the axis calibration, approximation and digitization error. Distinguish estimated readings from raw data. Check third-party licenses, adaptation terms and attribution before reusing assets.

### Reconstruct or design a figure

For a reconstruction, inventory the canvas, alignment guides, text, math, marks, connectors, legends, source assets and overlapping layers for each panel. For a new figure, first sketch the scientific relationships. Treat a concept rendering as a design draft. Use actual observations for measured examples and recompute quantitative plots from their sources. A visual prototype cannot supply missing values or labels.

Use the author's preferred medium when available. Preserve the data mapping and reproducible source of statistical plots. In an editable slide or vector diagram, use native text, shapes and connectors. Import each irreducible observation separately. A screenshot underneath a few text boxes leaves most of the figure uneditable. If a format cannot express a feature, identify that component and keep its editable source.

Build the most informative panel first. Render it, compare it with the reference at the same scale and fix the bounds, text and arrow endpoints before repeating it. Check the assembled canvas for clipping, different baselines, off-slide objects and unintended overlays. For a faithful reproduction, compare relative positions, line routes and proportions. Flag scientific errors in the reference before reproducing them or changing the science.

For a series, keep a shared record of variable names, symbols, colors, line styles, panel letters, physical sizes and typography. Recheck other panels when the author changes one. Label necessary scale changes. Export from the most recent author-selected editable file. Compare the export with the rendered proof and keep the original intact.

### Write the legend from the finished panel

Orient readers to the subject and conditions. Follow the actual panel order. Explain axes, units, encodings, missing observations, normalization, reference lines, crops, spatial scales and selection of examples. For a quantitative panel obtain the independent unit, sample count, summary, error definition and test from the [statistical record](results.md#audit-and-write-statistical-reporting). Distinguish a schematic, a measured example and an aggregate. Test whether the panel and legend support the intended reading without the main text.

### Turn a paper into a talk when requested

Identify the audience, time, delivery language and main question. Choose the decisive comparison and work back to the minimum background and methods needed to read it. Give each slide a purpose. Trace claims to pages, figures or records in the speaker notes or citations. Explain material assumptions before the result that depends on them. Leave space for the most important contrary result and the applicable limit.

Select panels for their evidence. Preserve scales, panel labels, experimental conditions and attribution. Split crowded displays instead of shrinking text. If a crop removes a shared legend or axis, restore it from the source. Keep titles and annotations editable. Render every slide and inspect its reading order, line breaks, font substitution and overlays at presentation size. Match numerical headlines to their sources. Distinguish the speaker's interpretation from the authors' findings.

## Check the figure at publication size

Before judging style, trace one key mark and one extreme or anomalous point to their actual source rows. Recompute the quantity, group, transformation, interval and direction. Match [symbols and units](write.md#check-equations-definitions-and-symbols) to axes and captions. Check scale breaks, clipping, smoothing and interpolation against the stated method. In diagrams, check that arrows distinguish observed inputs, calculated outputs and hypothetical mechanisms. If data change, look for obsolete labels or panels in the editable original, export and both clean and marked pages. Verify the rendered pages even when filenames are unchanged.

Use consistent symbols, colors and line styles for each variable. Prefer shared scales and legends for the same quantity across panels. Flag differing ranges prominently. Use line weight, markers and position to distinguish visual priorities. Reduce the figure to publication size and check it in grayscale so that color alone never carries the conclusion. Check panel labels, superscripts, subscripts, minus signs, scale bars, error bars, arrows and legends for clipping or overlap.

| Quantity | Calculation |
|---|---|
| Approximate final type size under uniform scaling | `original type size × final width / original width`, with both widths in the same unit |
| Effective horizontal raster resolution in pixels per inch | `retained native pixel width after cropping / displayed width in inches`. Calculate the vertical resolution separately using heights. |
| Minimum pixel width for the target density | `ceil(target pixels per inch × width in mm / 25.4)` |

Calculate resolution separately for each photograph inside a vector file. Metadata edits, enlarged screenshots and wrapping a raster in a vector file cannot add original detail.

Export as the journal specifies. Keep lines and text as vectors where possible, check font embedding and substitution, inspect transparency and retain the editable master. Verify that the figure in the manuscript matches the intended export. Check for duplicate names, repeated extensions, cached copies and search paths spanning multiple directories. After replacement, reflow captions and pagination, then update locations in the response letter.

## Diagnose whitespace before changing the layout

Inspect the affected page and its neighbors. Determine whether the gap comes from the image margins, float placement, paragraph pagination rules or space reserved by the template. Find the first object pushed out of place. Change one constraint at a time and recheck the order of later floats. Preserve required title areas, columns, section openings and proof marks. Avoid shrinking the body text, stacking negative spaces or forcing page breaks throughout the document as a first response.

| Symptom | Inspect first | Targeted correction |
|---|---|---|
| Large margins inside a figure | Original canvas, transparent borders, PDF page boxes and invisible objects outside the slide | Fix the source canvas first. If necessary, crop verified blank margins with `trim=left bottom right top,clip`, replacing the four names with measured lengths including units. Recheck axis labels, footnotes and error bars. |
| Large gap at the foot of a page followed by a figure or table | `\newpage`, `\clearpage`, restrictive `[H]` placement, `\FloatBarrier` and unbreakable blocks | Check whether the publisher requires these commands and remove redundant restrictions. Where the template allows, move the float declaration near its first citation and try `[htbp]`. Look upstream for an oversized float blocking later ones. |
| A tall float or `Float too large` | Combined height of the figure and caption, scaling, column width and class rules for double-column floats | Remove blank margins, regroup panels and fit the current `\linewidth`. When limiting height, allow room for the caption and use `keepaspectratio`. Where spanning columns is permitted, use `figure*` or `table*` as specified. Split a figure or table before shrinking text below legibility. |
| Gaps between paragraphs or a stranded heading | Forced line breaks, stretchable vertical space used to fill the page, indivisible tables and chains of paragraphs kept together | Remove layout-only breaks and empty paragraphs. Convert oversized blocks to structures that can break across pages. Keep a heading with its opening paragraph without tying several paragraphs into a page-sized block. |
| Table outside the margins or continuing without headers | Wide headings, fixed column widths, long cells and enclosing floats | Shorten headings, move definitions to notes and allow wrapping. In a permitted single-column layout, `longtable` can repeat headers outside a float. In two columns, split or reposition the table as the template allows. |
| Unexpected blank page or detached figure in Word | Show formatting marks. Check odd/even section breaks, Page break before, Keep with next, row splitting and picture anchors. | Adjust only affected paragraph styles and table rows. Try an inline image if it should move with the text and keep the caption with the figure. Preserve necessary sections, page numbering, headers and tracked changes. |

## Resolve build errors and verify the export

1. Confirm the editor, main file, template-required engine and bibliography tool. Follow any prescribed build procedure. Read the first substantive log error and the lines just before it. Fix the root cause and rebuild before addressing secondary errors.
2. For missing files or graphics, check relative paths, capitalization, extensions, archive structure and formats supported by the engine. For `Undefined control sequence`, inspect the first undefined command, spelling, package order and class version. For missing characters, check encoding, font coverage and the engine actually used, especially in mixed Chinese and English captions. Do not enable unrestricted shell execution for unverified external templates.
3. For unresolved references or question marks, check key uniqueness, placement of `\label` after `\caption` for figures and tables, and whether the bibliography database matches the build entry point. Run BibTeX or Biber as configured and recompile until references stabilize. Diagnose engine or environment failures separately from source syntax errors.
4. Trace `Overfull \hbox` to the affected line. Long URLs, equations and wide objects are common causes. Allow appropriate breaks, reformat the equation or adjust column widths. Assess the visible effect of `Underfull` warnings before editing. Preserve the scientific wording. Recheck units, decimals, signs, superscripts and subscripts at line breaks.
5. In Word, update fields, figure and table numbering and cross-references before exporting. Keep the original tracked copy. Reopen the final PDF, scan thumbnails for pagination problems, then inspect at reading size and enlarge critical panels. Check physical page order, printed page numbers, bookmarks, figures, tables, references and annotations. Look for missing pages, image compression and font substitutions. If you inspected only source files, identify the outputs that remain unverified. Return to the [submission checks](deliver.md) for the final attachments.
