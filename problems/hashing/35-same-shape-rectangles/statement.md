A framing shop lists each frame it stocks as `[width, height]`. Two frames are the **same shape** when their widths and heights are in the same proportion — a 2 by 3 frame and a 4 by 6 frame are the same shape, just different sizes.

Return the number of index pairs `i < j` whose frames are the same shape.

**Constraints**
- `1 <= rects.length <= 2 * 10^5`
- `rects[i].length == 2`
- `1 <= rects[i][0], rects[i][1] <= 10^9`
- `the proportion must be compared exactly; a floating point ratio is not accurate enough here`
