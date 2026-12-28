#!/usr/bin/env python3
"""Insert invisible [[SLIDE:N]] marker lines into script.md at paragraph boundaries, so a
later timing pass can align narration to the original lecture slide images. Markers are
stripped to nothing by render.py's strip_markdown (zero chars, zero words contributed), so
they do NOT change the cleaned text fed into chunk_text — meaning chunk boundaries, and any
already-rendered chunk-*.mp3 files, stay valid and reusable after this edit.
"""
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "script.md"

# (slide_number, unique anchor substring that starts the paragraph discussing that slide)
ANCHORS = [
    (1, "Let's begin with where we are. This is the title slide"),
    (4, "Before we touch any formulas, there is a conceptual slide worth pausing on"),
    (5, "So what is a meteorological satellite image, technically?"),
    (6, "Radiometric resolution answers the question: for any one pixel"),
    (7, "Now, a natural question follows immediately from that: if a modern 8-bit display"),
    (8, "The next slide grounds all of this in a real instrument: the Advanced Himawari Imager"),
    (9, "To work with any of this intelligently, you need a tool for seeing how brightness values"),
    (10, "Now we put those two reading rules to work in a genuine little visual puzzle, the quiz on slide 10"),
    (11, "Let's start with why we even bother enhancing images in the first place"),
    (12, "Now let's build the simplest possible enhancement curve: the linear stretch"),
    (13, "That next slide gives you four specific input values to run through the formula"),
    (14, "Let's look at one more linear-stretch example, this time based directly on physical temperature"),
    (15, "Next comes a different family of enhancement curve entirely: gamma correction"),
    (16, "The last point-operation technique in this session is histogram equalization"),
    (17, "Before we move to the next session, there is a short overview slide"),
    (18, "The example image is a real Himawari infrared Band 13 image, timestamped 0430 UTC"),
    (21, "Now, the first named curve: ZA."),
    (22, "The second named curve, and arguably the most operationally famous one"),
    (23, "How is a curve like BD actually distributed and used in practice?"),
    (24, "Let's actually read one of these tables, because the lecture gives us a real, official four-row"),
    (25, "The third named curve is MB, standing for \"Modified Brightness.\""),
    (26, "The final slide in this named-curves trio puts all three curves"),
    (27, "The overview slide names the basic building blocks: RGB imagery uses three channels"),
    (28, "The next slide illustrates the first form concretely: taking a single grayscale channel's gray input"),
    (30, "Following that is a real reference grid showing all 16 bands"),
    (31, "Now for the real composite example, the one you have in fact already implemented"),
    (33, "The next recipe is genuinely different: a three-channel composite using two visible channels"),
    (34, "The first band-math product is called Dust RGB"),
    (35, "The second band-math product is Night Microphysics RGB"),
    (36, "The final topic in this session is looping"),
    (37, "Everything from Session 2 through Session 4 has been what this lecture formally calls a point"),
    (38, "The specific spatial operations this lecture develops are two low-pass filters: mean and median"),
    (39, "This brings us to the single most concrete, fully-worked exercise in this entire lecture"),
    (40, "Now we move from the mathematics of filters into actually seeing real Python code"),
    (41, "The next slide revisits something called \"Practice number 2 with Python,\""),
    (42, "The next slide, labeled Practice 2.2, continues with the same URL"),
    (43, "The next slide is largely illustrative, referencing NOAA OSPO's full set"),
    (44, "We close this lecture with the single most fully legible piece of code"),
]


def main():
    text = SCRIPT_PATH.read_text(encoding="utf-8")
    for slide_n, anchor in ANCHORS:
        count = text.count(anchor)
        assert count == 1, f"slide {slide_n}: anchor found {count} times, expected 1: {anchor!r}"
        text = text.replace(anchor, f"[[SLIDE:{slide_n}]]\n\n{anchor}", 1)
    SCRIPT_PATH.write_text(text, encoding="utf-8")
    print(f"Inserted {len(ANCHORS)} slide markers into {SCRIPT_PATH}")


if __name__ == "__main__":
    main()
