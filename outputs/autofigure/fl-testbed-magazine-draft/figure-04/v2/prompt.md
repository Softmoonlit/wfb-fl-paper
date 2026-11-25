# Figure 4 v2: single-round A/B timing diagram

Generate a publication-quality PNG for a single IEEE magazine column (3.5 in). Use a tightly framed landscape figure, white background, dark sans-serif typography, thin cool-gray guides, flat pastel fills, straight edges, and restrained contrast. No title, subtitle, caption, or disclaimer inside the figure. No icons, gradients, arrows, shadows, badges, or extra text.

Draw one quantitative timeline using a common linear horizontal scale from 0 to 150 seconds, with ticks at 0, 30, 60, 90, 120, and 150 and the axis label `Time since model release (s)`. Time 0 is that condition's own round model release. Exactly six lane centers, top to bottom: `C03 A`, `C03 B`, `C08 A`, `C08 B`, `Server A`, `Server B`. Leave a little extra space between participant pairs. Use one left label per lane.

Use this table literally for the segment endpoints and dark acceptance mark positions:

| Lane | Model verified / all received | Training ends | Upload starts | Update accepted / all 10 accepted | Aggregation ends |
| --- | ---: | ---: | ---: | ---: | ---: |
| C03 A | 18 | 70 | 80 | 133 | |
| C03 B | 18 | 70 | 80 | 126 | |
| C08 A | 19 | 74 | 82 | 122 | |
| C08 B | 19 | 74 | 82 | 115 | |
| Server A | 22 | | | 133 | 143 |
| Server B | 22 | | | 126 | 136 |

Client lanes: four adjacent rectangular phases in light blue, teal, warm gray, and amber, labeled only in the legend: `Model delivery`, `Local training`, `Wait to upload`, `Upload to acceptance`. Server lanes: three adjacent phases in the same light blue, then soft slate blue and muted purple: `Model delivery`, `Collect updates`, `Aggregation`. The blue interval ends at model verification on client lanes and at confirmation that all clients received the model on server lanes. The boundary into `Aggregation` is acceptance of the tenth valid update, not evaluation completion.

Mark and label only the client update acceptance and server all-ten acceptance points, close to their own lane and point. These are `133`, `126`, `122`, `115`, `133`, `126` from top to bottom. The axis supplies the units. No other phase boundary has text or a number. Use a compact, six-swatch phase legend and a readable type size at one-column width. Match the relative positions of all segments exactly; no line extends beyond that lane's last event.

## Post-generation correction (not sent to the image model)

交付时将坐标轴、服务端行名和阶段图例统一为中文，数值及坐标范围保持不变。

Local `generate.py` succeeded using Responses model `gpt-6.2-sol` and image tool `gpt-image-2`. `work/run-001/figure.png` is the unmodified 1610 x 977 RGBA output. Some generated endpoints missed the specified linear scale and the background had alpha artifacts. `work/align_layers.py` samples the original six phase colors and redraws its layout with exact linear positions from `data.json` on a solid white background. The corrected 1575 x 940 PNG is packed at 450 dpi (3.5-inch width); `work/single-column-preview.png` was visually checked at 350 x 209 pixels.
