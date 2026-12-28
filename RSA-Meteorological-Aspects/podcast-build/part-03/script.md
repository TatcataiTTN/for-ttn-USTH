# Part 03 — RSA Lecture 3: Image Enhancement

Welcome back to the self-study podcast for Remote Sensing of the Atmosphere, the Meteorological
Aspects course at USTH. This is Part 3, covering Lecture 3 of Dr. Thanh Ngo-Duc's course: Image
Enhancement. In the first two lectures you built up the physical picture — how a meteorological
satellite sees the atmosphere, what the visible, infrared, and water-vapor channels mean, and how
to read a raw image. In this lecture we turn to a very practical question: once you have a raw
satellite image, how do you process it so that a human forecaster can actually see what matters in
it? That is what image enhancement means in this course — not changing the underlying data, but
changing how it is displayed so that the features you care about, like a typhoon's eye or a dust
plume, pop out instead of hiding in a sea of similar gray values.

This lecture is part 3 of the course's five-part outline, which you have already seen in Lectures 1
and 2. We will go through five sessions today. Session 1 covers digital images and radiometric
resolution — how many gray shades a sensor and a display can actually represent, and how to read a
histogram. Session 2 covers point operations: linear stretching, gamma correction, and histogram
equalization, each with a fully worked numerical exercise straight from the lecturer's own slides.
Session 3 covers three named, user-defined enhancement curves that meteorologists actually use day
to day: the ZA curve, the BD curve — also known as the Dvorak Hurricane Curve — and the MB curve.
Session 4 covers color composites: how to combine multiple channels into a single RGB image, and
two real band-math products, Dust RGB and Night Microphysics RGB. Session 5 covers spatial
filtering — the mean and median filters used to clean up noisy images — and finishes with a
hands-on look at real Python code for loading and enhancing a Himawari image. Let's get started.

Before we get into the slides themselves, let's fix four terms you will hear constantly for the rest
of this lecture, so that none of them trips you up later. The first is "digital number," almost
always abbreviated DN. A DN is simply the raw integer value stored for one pixel, before any human-
friendly processing is applied to it — it's the number a sensor actually records and a file actually
stores. The second term is "brightness temperature," abbreviated BT. For an infrared channel, a
satellite sensor doesn't measure temperature directly the way a thermometer does — it measures the
infrared radiation coming up from the Earth or from a cloud top, and then that radiation is converted,
using the physics of blackbody radiation, into an equivalent temperature: the temperature a perfect
blackbody emitter would need to have to radiate that same amount of infrared energy. That converted
value is the brightness temperature, and it is what almost every infrared enhancement curve in this
lecture is actually built around. The third term is "dynamic range," which just means the total span
between the lowest and highest values present in a dataset or representable by a display — we'll use
this word constantly when talking about stretching, squeezing, and trading off contrast between
different parts of an image. And the fourth is "deep convection," together with "tropical cyclone." A
tropical cyclone is the broad meteorological term covering what different regions call a hurricane or
a typhoon — an intense, rotating storm system that forms over warm tropical ocean water. Deep
convection refers to strong, vertically-towering thunderstorm activity, where warm, moist air rises
rapidly and carries cloud tops up to great heights in the atmosphere — and because temperature drops
with altitude, the tops of these deep convective clouds are extremely cold, which is exactly why so
many of this lecture's enhancement curves are specifically designed to make very cold brightness
temperatures stand out: cold cloud tops are often the visual signature of the most intense convection,
and intense convection is closely tied to a tropical cyclone's strength. Keep these four terms in mind
— DN, brightness temperature, dynamic range, and deep convection and tropical cyclones — because
every single session from here on builds directly on top of them.

## SESSION 1 (slides 1-10): Digital images & radiometric resolution

[[SLIDE:1]]

Let's begin with where we are. This is the title slide and the course outline slide, the same
five-part structure you saw in Lectures 1 and 2: this lecture, Lecture 3, is part 3, titled
"Enhancement of Meteorological satellite images." The section title slide right after it just says
"Image Enhancement" — that is the name of everything we are about to cover.

[[SLIDE:4]]

Before we touch any formulas, there is a conceptual slide worth pausing on: a illustration of the
idea of a "digital twin" of the Earth. The source cited on the slide is the UK Satellite Applications
Catapult. A digital twin is a model of a real system that is built up from, and continuously updated
by, real sensor data — a kind of living, data-driven copy of the real thing. Why mention this here,
in a lecture about image enhancement? Because every single enhanced satellite image you build in
this lecture is, in a small way, exactly that: a digital model derived from a stream of real sensor
numbers, reprocessed into a form a human or an algorithm can use. Keep that framing in mind through
the whole lecture — we are not making up pictures, we are re-expressing real numbers.

[[SLIDE:5]]

So what is a meteorological satellite image, technically? It is what this lecture calls a digital
image. Contrast that with an analog image — think of old photographic film, where brightness varies
continuously and smoothly across the frame. A digital image, by contrast, is acquired with
electronic sensors and stored as a grid of discrete numbers. Each tiny square of that grid is a
pixel, short for "picture element," and each pixel holds one number, or in a color image, a few
numbers. There is no in-between value hiding between two adjacent recorded numbers — the image has
already been chopped into a grid in space, and the brightness at each grid point has already been
chopped into a fixed set of allowed digital values. That second kind of chopping — brightness values
getting rounded to a limited set of allowed numbers — is what we are going to dig into right now,
because it is the single most important idea for the rest of the lecture: radiometric resolution.

[[SLIDE:6]]

Radiometric resolution answers the question: for any one pixel, how many distinct brightness levels
can the sensor and the display actually represent? The lecturer builds this up from first principles
using a very small, very clear toy example: a 2-bit imager. A "bit" is a single binary digit, a 0 or
a 1. With 2 bits per pixel, you can write exactly four different two-digit binary codes: 00, 01, 10,
and 11. The slide assigns these to four gray shades, in order from dark to light: 00 is the darkest
shade, 01 is dark gray, 10 is light gray, and 11 is the brightest shade. So a 2-bit sensor gives you
exactly 4 distinguishable gray levels — no more, no less. Every pixel's true brightness, however
subtly it might vary in reality, gets rounded to the nearest of those 4 allowed levels.

Now here is the key pattern the lecturer wants you to see: each extra bit you add doubles the number
of distinguishable shades. Go from 2 bits to 3 bits, and instead of 4 levels you get 8. Go to 4 bits,
and you get 16. The general rule is that an n-bit imager gives you 2 to the power of n distinct
levels. This is exactly the lecturer's own three-part exercise on this slide, so let's work through
it out loud, the same way you'd work it through on paper. First question: an 8-bit imager — how many
gray shades? You take 2 and raise it to the 8th power. 2 squared is 4, 2 cubed is 8, 2 to the 4th is
16, 2 to the 5th is 32, 2 to the 6th is 64, 2 to the 7th is 128, and 2 to the 8th is 256. So an 8-bit
imager gives you 256 distinguishable gray shades — that is the classic "8-bit image," the everyday
standard you'll see referenced again and again in this lecture. Second question: a 16-bit imager —
how many shades? Sixteen bits is double the exponent of 8 bits, so you are computing 2 to the 16th
power, which works out to 65,536 shades. That is a huge jump from 256 — sixteen bits doesn't just
give you a few more shades, it multiplies your available shades by 256 times. Third question: a
24-bit imager — how many shades? 2 to the 24th power equals 16,777,216 shades — over sixteen and a
half million distinct brightness levels. In the solution notes, these three numbers — 256, 65,536,
and 16,777,216 — were each checked two completely independent ways: computing 2 to the n directly,
and separately computing the equivalent exponential form, e to the power of n times the natural log
of 2. Both methods agree exactly on all three numbers, which is exactly the kind of double-checking
habit this whole self-study project insists on for every worked number.

[[SLIDE:7]]

Now, a natural question follows immediately from that: if a modern 8-bit display gives you 256
possible gray shades, can the human eye actually tell all 256 of them apart? This next slide poses
exactly that open question, and it is genuinely left open — there is no single, definitive number
printed on this slide or on any later slide in this lecture. What can honestly be said, drawing on
outside references the slide points toward — an Embry-Riddle Aeronautical University tutorial on
image enhancement, and Stanford's EE368 lecture notes on quantization — is this: in a single static
image, under ordinary viewing conditions, people typically distinguish somewhere in the rough range
of 30 to 64 separate gray levels at once. But if you let the eye adapt over time, moving between
different brightness ranges — say, looking at a dark part of a scene for a while, then a bright
part — the eye's effective range across all those adaptations can stretch up toward 700 to 900
distinguishable levels. Neither source commits to one precise number, and this lecture deliberately
does not either — so if you are ever asked "how many gray levels can the human eye see," the honest
answer is "it depends heavily on viewing conditions and whether you mean one static view or adaptation
over time," not a single magic number. This actually explains something practical: why 256 levels,
8 bits, became the comfortable industry standard for displays. It is comfortably more than what one
static glance at an image actually needs to look smooth to a human eye, giving a safety margin, but
it doesn't try to chase the much larger adaptation-based numbers, which would require far more bits
than is practical to store and transmit.

[[SLIDE:8]]

The next slide grounds all of this in a real instrument: the Advanced Himawari Imager, or AHI,
flying on the Japanese Himawari-8 and Himawari-9 geostationary satellites, with the authoritative
reference being the JMA Himawari Standard Data User's Guide. The general statement given is: an
n-bit digital number, abbreviated DN, can represent up to 2 to the n values. Then four concrete,
real examples are listed. An ordinary 8-bit display: 256 levels, same as our worked example above.
AHI Band 3, which is recorded at 11 bits: 2 to the 11th power equals 2,048 levels. AHI Band 13,
recorded at 12 bits: 2 to the 12th power equals 4,096 levels. And AHI Band 7, recorded at 14 bits,
the highest radiometric resolution among these four: 2 to the 14th power equals 16,384 levels. The
lecturer's exercise here is simply to confirm these four level-counts from their bit depths, which,
worked out by hand, all match exactly: 2 to the 8 is 256, 2 to the 11 is 2,048, 2 to the 12 is 4,096,
and 2 to the 14 is 16,384 — again each one checked two independent ways. There is an important
practical note tucked into this slide too: even though the sensor itself might record a band at, say,
14 bits of radiometric depth, giving over 16,000 possible raw values, the human eye looking at a
standard display still only distinguishes a limited number of adjacent gray steps in practice, with
luminance and viewing conditions mattering a lot — which connects directly back to the open question
from the previous slide. In other words, having a sensor that is radiometrically very precise doesn't
automatically mean a human looking at a plain gray-scale rendering of it will see all of that
precision — which is exactly the motivating problem that the rest of this lecture, image enhancement,
exists to solve: how do you take all that raw radiometric precision and intelligently compress or
redistribute it so that a human display, and a human eye, actually benefit from it?

It's worth pausing on why this doubling rule matters so much in practice, beyond just being a neat
mathematical pattern. If a sensor or a display has too few bits — too coarse a radiometric
resolution — then a smoothly varying real brightness, like the gentle gradient across a cloud edge
or the gradual temperature falloff moving away from a storm's eye, gets rounded down into a small
number of distinct, visibly separated bands rather than a smooth continuum. This visible banding
effect is sometimes called posterization, because the result looks like a hand-drawn poster with
flat color regions and hard edges between them, rather than a photograph with smooth gradients. Going
from 2 bits, with only 4 levels, up to 8 bits, with 256 levels, is the difference between an image
that looks like a crude 4-color poster and one that looks essentially smooth to the human eye under
ordinary viewing. This is exactly why the question on the next slide — how many gray shades can the
human eye actually resolve — matters so much for choosing a sensible bit depth: you want enough
levels that banding becomes invisible to a human looking at the display, but you don't need to chase
arbitrarily large numbers of bits beyond that point, since extra bits beyond what the eye can use in
a given viewing condition mostly just cost you extra storage and bandwidth without buying you any
additional visible benefit.

[[SLIDE:9]]

To work with any of this intelligently, you need a tool for seeing how brightness values are
distributed across an image, and that tool is the histogram. A histogram, in this context, counts how
many pixels fall into each interval of display DN — DN here meaning "digital number," the raw stored
brightness value. The slide walks through a real example: a Himawari-8 Band 13 grayscale image, with
its histogram plotted alongside it. The histogram's horizontal axis is Display DN, running from 0 to
255 — so this is the familiar 8-bit display range we just worked out. The vertical axis is pixel
count, running up to about 14,000 pixels at its tallest point. The real shape of this histogram has
two peaks: one large peak sitting around DN values of roughly 35 to 55, reaching close to 14,000
pixels, and a second, smaller peak at the bright end of the scale, near DN 255, reaching around
12,500 pixels. The slide states two reading rules directly, and these are worth memorizing because
they are used again on the very next slide. Rule one: if the histogram's mass is pushed toward 0 or
toward 255, that tells you the display is mostly dark or mostly bright overall. Rule two: if the
histogram forms a narrow cluster — a tight peak occupying only a small range of DN values — that
tells you the displayed image has only a small range of contrast; a wide spread, by contrast, means
the image is using a broad range of displayed brightness and so shows more contrast. One small aside,
just so you're not confused if you look at the original slide: the chart's own caption on this slide
has a typo in it, reading "pixels localtions are absent" — that error is kept exactly as printed in
the original lecture material, since this project only quotes and does not silently correct the
lecturer's source slides.

[[SLIDE:10]]

Now we put those two reading rules to work in a genuine little visual puzzle, the quiz on slide 10.
The setup: you are shown three images, labeled A, B, and C, and three histograms, numbered 1, 2, and
3, and the task is to match each image to its histogram using the two rules you just learned. Let's
reason through it the way you would on an exam. Image B is described as the brightest, most
"blown-out" of the three, with large bright or white areas — by rule one, mass pushed toward 255 means
a mostly bright display, so Image B should match the histogram whose mass is concentrated at high
DN values, with a tall spike near 255. That is Histogram 3. Image C is described as the flattest,
lowest-contrast image of the three — no true blacks, no true whites, a fairly uniform gray look
throughout. By rule two, a narrow cluster means a small range of displayed contrast, so Image C
matches the histogram with the narrowest cluster — that is Histogram 1. That leaves Image A, which is
described as having the best overall contrast of the three, spreading across a broad low-to-mid DN
range — so by elimination, and consistent with rule two in the opposite direction, a broad spread
means more displayed contrast, Image A matches Histogram 2, the one with the broadest spread. It's
worth being honest about what kind of answer this is: this is a reasoned visual match built directly
from the two stated rules, not a printed answer key from the original slide — a different, equally
careful reading of the same three images could in principle shift slightly, so treat this as the
best-supported reasoning rather than an unquestionable ground truth.

The second part of this quiz is a genuinely open reasoning question, with no printed answer on the
slide at all, so let's reason through it carefully, the way the lecturer clearly intends you to.
Picture a raw 12-bit infrared scene that shows a region of clear ocean sitting right beside a
developing typhoon. The question is: if you convert that raw 12-bit scene down into an 8-bit image
using a single, full-range linear stretch across the whole scene, which area is more likely to lose
real detail — the clear ocean, or the typhoon? The reasoning goes like this. A developing typhoon
spans an enormous range of brightness temperatures: you have very cold convective cloud tops reaching
far up into the atmosphere, down to a comparatively much warmer background temperature at the storm's
edges. Clear ocean, meanwhile, has a naturally narrow range of brightness temperatures — open ocean
doesn't vary nearly as dramatically as a developing storm does. Now, if you stretch the whole scene's
dynamic range linearly into 8 bits, that stretch is dominated by, and calibrated to, the very wide
span that the typhoon occupies. The ocean's naturally narrow true range of values then gets compressed
into only a very small number of discrete output DN steps within that same linear stretch. The
practical consequence is that small, but real, temperature differences within the clear ocean collapse
together and become indistinguishable in the final 8-bit image — even though visually the typhoon is
the far more dramatic, eye-catching subject in the scene, it actually keeps MORE distinguishable DN
levels after the stretch, precisely because it occupies more of the overall dynamic range that is being
stretched into the fixed 256-level output. So the somewhat counter-intuitive answer is: the clear
ocean is the one more likely to lose detail, not the storm. This is a genuinely important, transferable
idea that will come back again and again in this lecture: whenever you compress a wide range of raw
values into a fixed, smaller number of display levels, whatever occupies a smaller fraction of the
input range gets squeezed hardest, regardless of how visually dramatic or undramatic that feature is.
That idea is exactly what the rest of this lecture, image enhancement, is built to manage and control.

That brings us to the end of Session 1. Before you move on, make sure you can do three things without
looking anything up: compute 2 to the n for any bit depth n and explain why that's the right formula;
read a histogram and say, from its shape, whether an image is dark, bright, low-contrast, or high-
contrast; and explain, in your own words, why stretching a wide-range scene into a fixed number of
output levels squeezes the narrow-range parts of that scene the hardest. We'll check your
understanding with a short quiz checkpoint right at the start of the next session, covering slides 6
through 10 — four questions straight from the lecture's own bank. Then we move into Session 2, where
we finally build the actual enhancement curves that do this stretching, starting with the simplest
one: the linear stretch.

## SESSION 2 (slides 11-17): Point operations — stretch, gamma, histogram equalization

Quick checkpoint before we dive in: pause the audio now if you want to answer four quick questions
on everything from Session 1 — bit depth, the histogram-reading rules, and the dynamic-range
squeeze idea. When you're ready, press play and we'll continue.

Session 2 is the technical heart of this lecture, because it is where you learn the actual machinery
of image enhancement: point operations. A point operation is any transformation where the new value
of a pixel depends only on that one pixel's own old value — nothing about its neighbors matters.
We'll contrast this later, in Session 5, with spatial operations, where neighboring pixels matter
too. For now, everything in this session is a point operation: you feed in one number, a function
transforms it, and out comes one new number.

[[SLIDE:11]]

Let's start with why we even bother enhancing images in the first place. The purpose, as stated
directly on the slide, is to make images more interpretable for a particular application. Three
typical categories of enhancement are named: contrast enhancement, highlighting specific features,
and reducing noise. And there is a crucial piece of practical advice attached to this: you need to
well define your objective, or your expectation, before you choose an enhancement. This is not a
throwaway line — it is the single most important design principle in this entire lecture, and it
explains why there isn't just one "best" enhancement curve. The choice of which enhancement to apply
depends entirely on what question the image needs to answer. If your job is to spot a typhoon's cold
cloud tops, you want a curve that gives maximum contrast to cold temperatures, even if that means
sacrificing detail in warm regions you don't care about. If your job is to look at sea surface
temperature patterns, you want the opposite emphasis. Keep this principle in your head through every
single curve we cover for the rest of this lecture — ZA, BD, MB, gamma, histogram equalization, all
of them. None of them is universally "correct"; each one is a deliberate trade-off, built for a
specific interpretive goal.

[[SLIDE:12]]

Now let's build the simplest possible enhancement curve: the linear stretch. An enhancement curve, in
general, is just a graphical representation of the transformation that gets applied to every pixel
value, to improve how interpretable the image is. The specific example given on this slide maps an
input range of DN values from 50 to 200 into the full output range of 0 to 255 — remember, 0 to 255
is exactly the 8-bit display range we worked out in Session 1. This is not just a textbook example
either — this exact curve has already been implemented on real Himawari images in this course's own
hands-on practice exercise, the one on colour composites and DN image enhancement, so what you are
about to work out by hand is literally the formula running underneath code you may already have run
yourself.

Here is the lecturer's exercise: derive the linear transformation associated with this enhancement
curve. Let's do it step by step, exactly as you would on paper. We call the transformation function
phi, as a function of DN, the input digital number. We know the curve has three distinct pieces,
because a straight diagonal stretch can't be the whole story — you need to decide what happens to
input values below 50 and above 200 too, since those are outside the stretched range. Piece one: for
any input DN less than 50, the output is clamped at 0 — phi of DN equals 0 whenever DN is less than
50. Piece two, the actual linear stretch in the middle: for any input DN from 50 up to, but not
including, 200, the output rises in a straight line from 0 up to 255. To find the slope of that line,
you take the output range, which is 255 minus 0, giving 255, and divide it by the input range, which
is 200 minus 50, giving 150. So the slope is 255 divided by 150. The line has to pass through the
point where input is 50 and output is 0, so the formula for this middle piece is phi of DN equals
255 over 150, times the quantity DN minus 50. Piece three: for any input DN at or above 200, the
output is clamped at the maximum, 255 — phi of DN equals 255 whenever DN is 200 or greater. That full
three-piece function is the complete answer, and it is the exact same formula that the very next
slide's worked exercise is going to plug numbers into, so make sure this three-piece structure is
solid in your head before moving on.

[[SLIDE:13]]

That next slide gives you four specific input values to run through the formula: 30, 125, 180, and
220. Let's work through all four, out loud, one at a time, the same way the lecturer's own three-part
exercise asks you to. First, write down the piecewise formula again, so it's fresh: phi of DN is 0 for
DN below 50; it's 255 over 150 times DN minus 50 for DN from 50 up to 200; and it's 255 for DN at or
above 200. Second part of the exercise: compute the outputs. Input 30: since 30 is less than 50, we're
in the first piece, so the output is simply 0 — no detail at all survives below 50 in this stretch.
Input 125: since 125 sits between 50 and 200, we use the middle formula. 125 minus 50 is 75. 255
divided by 150 is 1.7. Multiply 1.7 by 75, and you get 127.5. So f of 125 equals 127.5 — right about
the middle of the output range, which makes sense since 125 is also roughly in the middle of the
50-to-200 input window. Input 180: 180 minus 50 is 130. 1.7 times 130 equals 221.0. So f of 180
equals 221.0 — close to the top of the range, since 180 is close to the top of the 50-to-200 window.
Input 220: since 220 is at or above 200, we're in the third piece, so the output is clamped at 255.
To be extremely precise about how these four numbers were checked: the solution notes confirm every
one of them two completely independent ways — once using the piecewise formula directly, by hand,
and once using a numerical interpolation function, NumPy's "interp," fed the same breakpoints — and
the two methods agree exactly on all four results: 0, 127.5, 221.0, and 255.

Now for the third and most conceptually important part of this exercise: what detail disappears at
either end of the stretch? Think back to what we just computed. Input 30 maps to 0. But so does input
20, input 10, input 0 — every single input value below 50 maps to that same single output value, 0.
Likewise, at the top end, input 220 maps to 255, but so does input 210, input 240, input 255 itself —
every input value at or above 200 maps to that same single output value, 255. This is the critical
insight: those input values haven't just been dimmed or brightened a little — they have become
completely, permanently indistinguishable from each other in the displayed image. Two pixels that
started out with genuinely different brightness — say DN 10 and DN 40 — are shown as exactly the same
shade after this stretch, with zero way to tell them apart just by looking at the enhanced image. Only
the narrow 50-to-200 band of input values keeps a one-to-one mapping, where every distinct input still
produces a distinct output. This is the exact same dynamic-range-squeeze idea you reasoned through at
the end of Session 1 with the typhoon-versus-ocean question, now made completely explicit and
mathematical: a linear stretch is a deliberate trade — it buys you sharp, high-contrast detail inside
your chosen window, at the direct cost of total detail loss outside that window.

Before moving on, let's sanity-check the two breakpoints themselves, exactly at the boundaries, since
boundary values are exactly where mistakes most often creep in when people implement a piecewise
function in code. At input DN exactly equal to 50: the formula definition says the first piece
applies for DN strictly less than 50, and the second piece applies starting at DN equal to 50, so an
input of exactly 50 falls into the second piece. Plugging 50 into that middle formula: 50 minus 50 is
0, and 1.7 times 0 is 0. So f of 50 equals 0 — which is reassuring, because it means the function is
continuous right at that boundary, with no sudden jump: approaching from below gives 0, and the value
exactly at 50 is also 0. Now check the other boundary, at input DN exactly equal to 200: the formula
says the second piece applies for DN strictly less than 200, and the third piece, the flat ceiling at
255, applies starting at DN equal to 200. Plugging 200 into the middle formula just for comparison:
200 minus 50 is 150, and 1.7 times 150 is 255 exactly. So approaching from just below 200 using the
middle formula also gives 255, and the ceiling piece gives 255 too — again, no discontinuity, the
pieces meet up perfectly at both breakpoints. This kind of boundary check is exactly the habit you
want whenever you implement a piecewise enhancement curve in real code: confirm that your three pieces
actually agree with each other at the two breakpoints, rather than accidentally leaving a gap or an
overlap between them. This same squeezing-at-the-ends behavior has a very close analogy in ordinary
photography, if that helps make it concrete: photographers call it "clipping" when a part of a scene
is so bright it saturates the sensor to pure white, or so dark it saturates to pure black, with all
the real detail in that clipped region lost for good, exactly the way every input below 50 and every
input above 200 is lost for good in this enhancement curve.

[[SLIDE:14]]

Let's look at one more linear-stretch example, this time based directly on physical temperature rather
than raw DN. The slide states a general principle: increasing the slope's magnitude gives more display
levels to a given temperature interval — the steeper the line, the more distinguishable output shades
that temperature range gets. Two concrete numbers are given. Cold cloud tops, defined here as the range
from minus 80 up to minus 30 degrees Celsius, are given 4 DN per degree Celsius of slope. The warmer
background, from minus 30 up to plus 40 degrees Celsius, is given only about 0.64 DN per degree
Celsius. The exercise asks: how many times more display contrast do the cold cloud tops get compared
with the warm background? That's a simple ratio: 4 divided by 0.64. Let's do that division carefully.
0.64 times 6 is 3.84. 0.64 times 6.25 is exactly 4. So 4 divided by 0.64 equals 6.25. The cold cloud
tops get roughly six and a quarter times more display contrast per degree than the warm background
does. This result comes straight from the slide's own two slope numbers, and it is entirely consistent
with the stated design goal of this kind of piecewise stretch: you are deliberately sacrificing contrast
in the warm background, which meteorologically is usually less interesting for storm monitoring, in
order to make the cold convective cloud — the part of the image most strongly tied to a developing
storm's intensity — stand out as clearly as possible.

[[SLIDE:15]]

Next comes a different family of enhancement curve entirely: gamma correction. Where the linear stretch
we just covered is a straight-line, piecewise function, gamma correction is a smooth power-law curve.
The formula, exactly as given on the slide, is s equals c times r to the power of gamma, where r is
the normalized input, constrained between 0 and 1, s is the normalized output, and c is set to 1 for
this lecture's purposes, so it drops out and the formula simplifies to s equals r to the power of
gamma. Three specific gamma values are shown as curves on the slide: gamma equal to 0.45, gamma equal
to 1, and gamma equal to 2.2. The slide states two rules about what gamma does, and these are worth
memorizing: when gamma is less than 1, the image gets brighter overall, and dark tones specifically
get expanded, meaning more distinguishable shades are given to the shadows. When gamma is greater than
1, the image gets darker overall, and bright tones get expanded instead, meaning more distinguishable
shades are given to the highlights.

Let's work the lecturer's exercise by hand: at a normalized input of r equals 0.5 — exactly the
midpoint of the 0-to-1 range — what output s does each of the three gamma values produce? Start with
gamma equals 0.45. We need 0.5 raised to the power of 0.45. Raising a number between 0 and 1 to a
power less than 1 always pushes the result upward, closer to 1, compared to the base itself — so we
should expect an output bigger than 0.5. Worked out numerically, 0.5 to the power of 0.45 equals
approximately 0.7320. That confirms the rule: gamma less than 1 brightens, since the output, 0.7320,
is noticeably larger than the input, 0.5. Next, gamma equals 1. Any number raised to the power of 1 is
just itself, so the output is exactly 0.5000 — this is the identity transformation, no change at all,
which matches what you'd expect since gamma equals 1 is the boundary case between brightening and
darkening. Finally, gamma equals 2.2 — a very commonly used value in display technology, incidentally,
because it roughly matches the way old cathode-ray-tube monitors naturally respond, which is part of
why it became a broadly used standard. We need 0.5 raised to the power of 2.2. Raising a number between
0 and 1 to a power greater than 1 always pushes the result downward, closer to 0 — so we expect an
output smaller than 0.5. Worked out numerically, 0.5 to the power of 2.2 equals approximately 0.2176.
That confirms the second rule: gamma greater than 1 darkens, since 0.2176 is noticeably smaller than
the input 0.5. Each of these three results, 0.7320, 0.5000, and 0.2176, was checked two independent
ways in the solution notes: once as a direct power operation, and once by rewriting it as an
exponential, e to the power of gamma times the natural log of r — and both methods agree exactly.

[[SLIDE:16]]

The last point-operation technique in this session is histogram equalization, which is conceptually
different again from both the linear stretch and gamma correction, because instead of picking a fixed
formula in advance, it builds its transformation directly FROM the image's own existing histogram. The
building block is the cumulative distribution function, F of r, defined as the fraction of all pixels
in the image whose display count is less than or equal to r. As r increases from 0 up toward 255, F
of r climbs from near 0 up to exactly 1, since eventually every pixel is counted. There is one small
wrinkle: F sub min, defined as the first nonzero value that this cumulative function takes — this
matters because the full equalization formula needs to stretch starting from that first nonzero point,
not from a theoretical zero that might not actually occur in the image. The complete formula, exactly
as given on the slide, is: s equals the rounded value of 255 times the quantity F of r minus F sub
min, all divided by the quantity 1 minus F sub min. In words: take how far a given pixel's cumulative
fraction is above the very first nonzero cumulative fraction, express that as a fraction of the total
remaining room up to 1, and then scale that fraction up to the full 0-to-255 output range, rounding to
the nearest whole DN.

The slide illustrates this with a low-contrast input image turning into a much higher-contrast,
equalized output image. The lecturer's exercise applies this formula to a synthetic histogram — and
it's worth being explicit that this test histogram is explicitly described as synthetic, with DN values
clustered tightly in the range 100 to 140, NOT real satellite data; it exists purely to demonstrate how
the formula behaves, not to represent an actual meteorological scene. Before equalization, this
clustered input has a standard deviation of 11.8, confined within that narrow range of 100 to 140 —
a classic low-contrast histogram, a narrow cluster in the language of Session 1's reading rules. After
applying the equalization formula, the output has a standard deviation of 75.4, now spread across the
full range of 0 to 255. That is more than a six-fold increase in spread — 75.4 divided by 11.8 is
roughly 6.4 — confirming visually and numerically that the formula does exactly what it promises: it
takes a narrow, low-contrast input range and spreads it out to make much fuller use of the available
0-to-255 output scale. In the solution notes, this was implemented two separate ways — an explicit
loop computing each pixel's new value one at a time, and a fully vectorized version using array
operations — and the two implementations agreed exactly, which is the standard double-check pattern
you'll see applied to every numerical claim in this course.

[[SLIDE:17]]

Before we move to the next session, there is a short overview slide that names everything still ahead
of us: linear shifting, linear stretch (which we've now covered in detail), user-defined enhancement
curves with the names ZA and BD, where BD stands for "Brightness and Darkness," and MB, plus color
enhancement. We've already built linear stretch, gamma, and histogram equalization by hand in this
session. In Session 3, we turn to those three named, user-defined curves — ZA, BD, and MB — which are
not abstract formulas like gamma, but specific, purpose-built curves that working meteorologists
actually use, especially for tropical cyclone monitoring.

To check your understanding before we continue: can you write down, from memory, the three-piece
formula for a linear stretch and explain what gets lost at each end? Can you state, without looking,
which direction gamma less than 1 pushes the image, and which direction gamma greater than 1 pushes
it? And can you explain in one sentence what histogram equalization does differently from a plain
linear stretch? We'll check eight questions on this session in two checkpoints — four right at the
start of Session 3, covering the linear stretch and piecewise material, and four more a little further
into Session 3, covering gamma and histogram equalization. Let's move on.

## SESSION 3 (slides 18-26): User-defined curves — ZA, BD/Dvorak, and MB

Checkpoint first: four questions on the linear stretch and the piecewise brightness-temperature
example from Session 2. Pause now if you'd like to answer them, then press play to continue.

Session 3 moves from generic mathematical curves — straight lines, power laws, cumulative
distributions — to curves that were purpose-built by and for meteorologists, with specific names
you will see again if you ever work with real operational satellite imagery software: ZA, BD, and
MB. Before we meet them individually, let's ground ourselves with one more real linear-enhancement
example, because it sets up the exact physical range these named curves are designed to work within.

[[SLIDE:18]]

The example image is a real Himawari infrared Band 13 image, timestamped 0430 UTC on the 22nd of
November, 2017, used here to illustrate linear enhancement on a temperature-coded display. The slide
right after it states a number that is worth memorizing, because it recurs: in a meteorological
sense, temperature of interest for satellite work is almost entirely contained within the range from
minus 80 degrees Celsius up to plus 40 degrees Celsius. One small note on the source material: the
original slide has a minor typo, writing "sens" instead of "sense" — kept as printed, since this
project quotes the lecturer's slides exactly rather than silently fixing small typos. This minus 80
to plus 40 degree range should look familiar — it is exactly the same range used in the piecewise
stretch exercise back in Session 2, where cold cloud tops from minus 80 to minus 30 got 4 DN per
degree, and the warmer background from minus 30 to plus 40 got only 0.64 DN per degree. Right after
this is a blank page in the original PDF deck — a genuine transition slide with no content, not a
scanning error, just an intentional pause in the lecturer's original material before the next topic
begins.

[[SLIDE:21]]

Now, the first named curve: ZA. The defining idea, stated directly on the slide — with two small
typos in the original wording, "darken" and "brightnen," again kept exactly as printed — is that ZA
darkens the warm areas and brightens the cold areas. The purpose given is to better identify cold
cloud related to deep convection — remember, deep convective clouds, the kind associated with strong
thunderstorms and developing tropical systems, have very cold cloud tops, so a curve that pushes cold
areas toward bright display values makes those storms visually obvious at a glance. This is not an
abstract curve either: it is exactly the curve already implemented, with concrete numbers, in this
course's own hands-on practice exercise on colour composites and DN enhancement. Those concrete
breakpoints are: input x-values of 0, 50, 100, 200, 225, and 255, mapping to output y-values of 0, 0,
100, 200, 255, and 255. Those breakpoints were originally read off a classroom photograph, and the
good news is that the official curve chart appearing later in this very lecture, on slide 26,
independently confirms that same shape directly from the lecturer's own official material — so what
started as a careful reading of a photo has now been corroborated by the primary source.

[[SLIDE:22]]

The second named curve, and arguably the most operationally famous one in tropical meteorology, is
BD — standing for "Brightness and Darkness." It has another, more widely recognized name as well: the
Dvorak Hurricane Curve, used for Tropical Cyclone Classification, with the reference source given as
the University of Wisconsin's tropical cyclone group, tropic.ssec.wisc.edu. For infrared image
enhancement specifically, the purpose of the BD curve is to enhance the contrast between two very
specific features of a tropical cyclone: the dark, warm eye at the storm's center, and the bright,
cold cloud tops surrounding it. By pushing those two features toward strongly different display
values, the BD curve makes the tropical cyclone's eye dramatically more visible to a forecaster
glancing at the image — which, for operational forecasting, where a clearly visible eye is one of the
classic signs used to estimate a storm's intensity by eye using the Dvorak technique, is enormously
useful.

It's worth understanding, in general terms, why having a visibly obvious storm eye matters so much
operationally, since that's the whole reason the BD curve exists in the first place. The Dvorak
technique, which this curve is named after and built to support, is a method forecasters use to
estimate a tropical cyclone's intensity directly from satellite imagery, without needing an aircraft
or a buoy inside the storm itself — by examining features like how distinct and symmetric the storm's
eye looks, and how organized its surrounding cloud pattern is. A storm with a sharply defined, clearly
visible eye surrounded by a tight, cold, symmetric ring of cloud is generally judged to be more intense
than one with a messy, poorly organized cloud shield and no clear eye at all. Since this whole method
depends on a human forecaster actually being able to SEE the eye clearly in the first place, any
enhancement curve that makes a marginal, hard-to-see eye pop out more clearly has immediate, practical
value for real-time storm intensity estimation — which is exactly the gap the BD curve, with its sharp,
deliberately discontinuous jumps right at the eye's characteristic brightness-temperature range, is
built to fill.

[[SLIDE:23]]

How is a curve like BD actually distributed and used in practice? Not as a single formula, but as
breakpoint text files, in a specific format the slide names explicitly: "Brightness-Blue-Green-Red."
Each line of such a file gives one brightness breakpoint — or, specifically for the infrared
4-micron band, a brightness-temperature breakpoint — together with the RGB output triplet that
brightness range should be displayed as. The source given for these official tables is NOAA's Office
of Satellite and Product Operations, at ospo.noaa.gov.

[[SLIDE:24]]

Let's actually read one of these tables, because the lecture gives us a real, official four-row
excerpt from something called the "EU TABLE BD" — again, this is explicitly an excerpt, not the
complete table, but these four rows are genuine, official values. The table has four columns:
Brightness, Blue, Green, and Red. Row one: brightness range 199 to 208 maps to Blue 160, Green 160,
Red 160 — equal values across all three channels, meaning a light gray. Row two: brightness range
209 to 214 maps to Blue 0, Green 0, Red 0 — pure black. Row three: brightness range 215 to 220 maps
to Blue 255, Green 255, Red 255 — pure white. Row four: brightness range 221 to 225 maps to Blue
136, Green 136, Red 136 — a mid gray. The lecturer's exercise simply asks: what RGB triplet does
each brightness interval receive? And we've just answered that directly from the table: 199 to 208
gives light gray, 209 to 214 gives black, 215 to 220 gives white, and 221 to 225 gives mid gray.

But the truly important thing to notice here isn't just reading the table correctly — it's noticing
HOW DRAMATICALLY the output color jumps across a very narrow input range. Look at the input spans:
199 to 225 is a total range of only 26 brightness units, yet within that narrow 26-unit span, the
output swings from light gray, to black, to white, back to mid gray — gray, black, white, gray, in
that order. A continuous, smooth stretch could never produce jumps like that; this is a deliberately
discontinuous, zigzagging design. And that zigzag is exactly WHY the BD curve is so operationally
useful: it is purpose-built to flag one specific, narrow band of input values — in this case,
corresponding to the temperature band associated with a storm's eye — using a highly visible,
impossible-to-miss color change, rather than a smooth gradient a forecaster might glance past. There
is also a nice piece of cross-verification baked into this slide's documentation: a classroom photo
seen earlier in this project showed a longer, eleven-row version of a similar BD table, and these
four officially-sourced rows match that photo's corresponding rows exactly. That agreement supports
the photo's overall reliability, but it's worth being precise about the limits of that support: the
OTHER rows in that eleven-row photo, beyond these four, are still not independently confirmed by any
official source available here — so only these four officially-documented rows are actually used
anywhere in this course's site content, and no numbers from the unconfirmed remainder of that photo
are presented as fact.

[[SLIDE:25]]

The third named curve is MB, standing for "Modified Brightness." Its defining feature is a
user-defined threshold applied specifically to brightness temperatures less than minus 35 degrees
Celsius, used to show cold cloud tops. This curve is described as being preferred by meteorologists,
particularly for tropical cyclone monitoring — the same general application area as the BD curve, but
achieved with a different curve shape.

[[SLIDE:26]]

The final slide in this named-curves trio puts all three curves — ZA, MB, and BD — side by side as
real curve charts, each plotted as input 0 to 255 on one axis against output 0 to 255 on the other,
with a black identity line included on each chart for reference, showing where input would equal
output with no enhancement at all. Let's describe each curve's real shape carefully, since this is
genuinely useful intuition for recognizing these curves if you ever see them again. ZA matches
exactly the breakpoints we already named: it stays flat at output 0 up through input 50, then rises
steeply to meet the identity line right around input 100, then runs roughly parallel to the identity
line — meaning roughly a one-to-one mapping with no extra stretching or compression — across the
range from 100 to 200, then rises steeply again up to 225, and finally flattens out at output 255
from there onward. MB starts out following a similar shape to ZA at first, but then does something
much more complex: it zigzags. It rises above the identity line, reaching a peak around the point
input 170, output 160, then steps sharply downward near input 190, output 120, then drops very
sharply toward output 0 around input 210, before shooting back up to output 255 around input 225 to
230. It's worth being precise here too: no breakpoint table is actually given anywhere in this
lecture for MB, unlike for BD — so only this visually-described shape is reported, and no numeric
breakpoints are invented for MB that the lecture itself doesn't provide. Finally, BD also zigzags, in
roughly the same input range as MB, from about 195 to 230, and those zigzag jumps you can see on the
chart — high, then low, then high, then mid — match up exactly with the 160, 0, 255, 136 sequence of
output values from the four-row lookup table we read on the earlier slide. Seeing that same
numerical sequence show up visually as a chart confirms that the table and the chart are describing
the exact same underlying curve, just in two different representations — one as numbers, one as a
picture.

Stepping back for a moment: why do ZA, MB, and BD all zigzag or jump sharply in roughly that same
input range, somewhere around input DN 190 to 230? Because that input range is precisely where the
brightness temperatures of interest for tropical cyclone classification — the boundary between a
storm's warm eye and its surrounding cold cloud shield — happen to fall, once brightness temperature
has been mapped onto this particular 0-to-255 display scale. Each curve attacks that same critical
boundary with a different trade-off: ZA with a straightforward, if steep, two-stage ramp; BD with
sharp, officially-tabulated jumps; and MB with its own more elaborate zigzag. All three exist for
essentially the same underlying meteorological reason, which ties straight back to the core design
principle from the start of Session 2 — well-defined objective first, curve chosen to match it — and
in this case, the shared objective across all three curves is making a tropical cyclone's eye and
cold cloud shield as visually obvious as possible.

That's the full set of three named curves. Before we move to Session 4 on color composites, make sure
you can answer this without looking: what does ZA do to warm versus cold areas, and why would a
forecaster want that? What is BD's more famous alternate name, and what specific storm feature is it
designed to highlight? And why does a narrow 26-unit brightness range in the BD table produce such
dramatically different output colors? We've placed two more checkpoints in this session: a group of
three questions right at the top of Session 4, covering ZA and the BD breakpoint table, and a smaller
group of two questions a little later, covering MB and the three-curve comparison. Let's move on to
color composites.

## SESSION 4 (slides 27-36): Color composites & band-math RGB products

Checkpoint first: three questions on the ZA curve and the BD breakpoint table. Pause now if you'd
like to answer them.

Everything in Sessions 1 through 3 operated on a single channel of data at a time — one grayscale
image, mapped through one enhancement curve, into another grayscale image, just with better contrast
in the region you cared about. Session 4 adds a second dimension of enhancement entirely: color. The
human eye can distinguish far more distinct colors than it can distinguish shades of gray, so if you
can encode meteorologically meaningful information into color rather than just brightness, you can
pack much more information into a single image that a forecaster can absorb at a glance.

[[SLIDE:27]]

The overview slide names the basic building blocks: RGB imagery uses three channels, Red, Green, and
Blue — the same three-primary-color system used in essentially all digital color displays. Two
distinct forms of RGB imagery are named here, and it's worth keeping them conceptually separate,
because the rest of this session covers both in turn. The first form is "RGB from one channel" — a
single grayscale channel's values get mapped into a color image, typically through some kind of color
lookup table, rather than staying gray. The second form is a genuine "RGB composite," built from two
or three genuinely different channels of data — for instance putting one channel's values into Red,
a second channel's values into Green, and a third channel's values into Blue. The source cited for
this framework is a JMA document specifically about RGB composite construction.

[[SLIDE:28]]

The next slide illustrates the first form concretely: taking a single grayscale channel's gray input
values and converting them into an RGB color image, using some color-mapping scheme. Right after it,
a side-by-side comparison slide shows a plain infrared image next to the same scene with color
enhancement applied — this slide is image-only, with no new numeric data to extract, but it drives
the point home visually: the colored version reveals structure at a glance, like cloud-top temperature
gradients, in a way the plain grayscale infrared image genuinely does not, simply because color gives
the eye a second dimension of discrimination beyond brightness alone.

[[SLIDE:30]]

Following that is a real reference grid showing all 16 bands of the Advanced Himawari Imager laid out
side by side, with the source data credited to the Australian Bureau of Meteorology. This slide is
primarily a visual reference — a reminder of just how many distinct channels AHI actually records, from
visible light bands through several shortwave- and mid-infrared bands, up through the thermal infrared
bands we've been discussing throughout this lecture. Having all 16 side by side makes clear just how
much raw material is available to build genuine multi-channel RGB composites from, rather than relying
on any single band alone.

[[SLIDE:31]]

Now for the real composite example, the one you have in fact already implemented if you've worked
through this course's hands-on practice exercises. The example is dated — a real scene from the 28th
of October, 2020, at 07 UTC, combining VIS, the visible channel, and IR, the infrared channel. The
recipe: tint the VIS channel yellow, tint the IR channel blue, then overlay the two tinted channels
together. The purpose of this particular combination is to quickly differentiate cloud thickness at a
glance. The slide gives an explicit reading key for interpreting the resulting colors, and this key is
worth memorizing since it's exactly what you'd use operationally: a yellow-gray color indicates warm,
low cloud; a color from white through gray indicates thick, cold cloud; a gray-blue color indicates
cirrus, the thin, high, wispy ice clouds; and a pure blue color indicates open ocean with no cloud at
all. The reason this reading key works is worth understanding, not just memorizing: visible-channel
brightness mostly tells you about reflectivity — thick, bright clouds reflect a lot of sunlight back,
showing up bright in VIS, hence a strong yellow tint, while the dark ocean reflects very little,
contributing almost no yellow. Infrared brightness, once appropriately enhanced, tells you about
temperature, with cold cloud tops showing up bright in the tinted-blue IR channel. So a thick, cold
cloud is bright in BOTH channels, which combined additively gives you a near-white result; a warm, low
cloud is bright mostly in VIS alone, since low clouds, while reflective, are not especially cold,
giving you a yellow-gray; cirrus, being thin, lets some infrared signal from the warmer surface or
lower clouds beneath it through while still being somewhat cold itself, giving a gray-blue mixture; and
clear ocean, being both dark in VIS and comparatively warm in IR, ends up as close to pure blue since
neither channel contributes much extra brightness. This is exactly the technique already implemented on
real data in two separate hands-on exercises in this course: the second practice exercise comparing
Himawari VIS and IR directly, and part one of the practice exercise on colour composites and DN image
enhancement, specifically its steps 1.2 through 1.4, which walk through tinting VIS yellow, tinting IR
blue, and compositing the two together. The very next slide simply repeats this same 28th-October 2020,
07-UTC example, but with explicit "yellow" and "blue" labels placed directly on each channel's image —
there's no new content there beyond what we've just covered, just a clearer labeled version of the same
example.

[[SLIDE:33]]

The next recipe is genuinely different: a three-channel composite using two visible channels and one
infrared channel, rather than one visible and one infrared. Specifically: VIS1, at a wavelength of 0.7
micrometers, is mapped to the Red channel; VIS2, at 0.95 micrometers, is mapped to the Green channel;
and IR, at 11 micrometers — the same thermal infrared wavelength we've been discussing throughout this
lecture — is mapped to the Blue channel. The reading key given for this composite is: green or yellow
indicates land; dark blue indicates open ocean; white indicates thick and high cloud; yellow indicates
either low cloud or snow — note that those last two can genuinely look similar in this composite, which
is a real limitation worth knowing about if you ever use this recipe operationally; and purple or blue
indicates cirrus. It's worth flagging honestly that this particular three-channel recipe has NOT yet
been implemented in this course's own hands-on practice exercises, since those currently use one
visible plus one infrared channel rather than two visible channels — so this is a real, documented
recipe from the lecture, but it remains a possible future extension of the practice work rather than
something you've already run yourself.

Next, we move from simple channel-tinting composites into genuine band math — where instead of just
assigning raw or lightly-adjusted channel values to Red, Green, and Blue, you first compute a derived
quantity from two channels, and THEN assign that derived quantity to a color channel. The specific
derived quantity introduced here is called Brightness Temperature Difference, abbreviated BTD, which
is simply the subtraction of two co-located infrared bands' brightness temperatures from each other —
"co-located" meaning the same spot on the ground, just measured by two different spectral bands at
that same moment.

[[SLIDE:34]]

The first band-math product is called Dust RGB, and it's specifically designed to make airborne
mineral dust visible against clouds and clear sky, something that is notoriously difficult to spot in
any single raw infrared channel alone, since dust, cloud, and clear sky can all show deceptively
similar raw brightness temperatures in isolation. Two real recipes are given, for two different
satellite instruments, and it's worth noting both exist and use genuinely different band numbers
because they're built for different instruments with different available channels. For EUMETSAT's
SEVIRI instrument: Red is set to the brightness temperature at 12.0 micrometers minus the brightness
temperature at 10.8 micrometers; Green is set to the brightness temperature at 10.8 micrometers minus
the brightness temperature at 8.7 micrometers; and Blue is set simply to the brightness temperature at
10.8 micrometers on its own, with no subtraction. For Himawari's AHI instrument, using its own band
numbering: Red is Band 15's brightness temperature minus Band 13's; Green is Band 13's minus Band 11's;
and Blue is simply Band 13's brightness temperature alone. A real, dated example is given: Asian dust,
labeled "A-A" on the slide, observed at 01:20 UTC on the 30th of April, 2017, with sources credited to
JMA's HimawariCast Newsletter number 11, figure 6, and to EUMETSAT's own published RGB best-practices
documentation. It's worth being explicit about how these numbers should be treated: these are real,
documented instrument band-math formulas taken directly from operational meteorological agencies, not
a physical law that this course needs to re-derive from first principles — so they are quoted here
exactly as published, with no additional Python verification attempted, which is exactly the same
treatment given to a similar reference table, the albedo table, back in Lecture 2.

It's worth understanding, at least qualitatively, why subtracting two infrared bands from each other
can reveal dust when neither band alone clearly does. Different materials in the atmosphere — clear
sky, water cloud, ice cloud, and airborne mineral dust — don't all absorb and re-emit infrared
radiation identically at every wavelength; each one has its own characteristic spectral signature,
responding somewhat differently as you move from one infrared band to a neighboring one. Looking at
any single band's absolute brightness temperature in isolation often can't cleanly separate dust from
cloud or clear sky, because their absolute temperatures can overlap and look deceptively similar. But
because dust's spectral signature differs from cloud's and from clear sky's in how it responds moving
from one band to the next, the DIFFERENCE between two bands' brightness temperatures — precisely what
BTD computes — tends to separate these materials much more cleanly than any single band's raw value
can on its own. Stacking three such band differences into the three color channels, Red, Green, and
Blue, the way the Dust RGB recipe does, then lets a human eye distinguish dust from cloud and clear
sky by color alone, at a glance, in a way that scanning through single-band grayscale images one at a
time simply doesn't support nearly as well.

[[SLIDE:35]]

The second band-math product is Night Microphysics RGB, designed for exactly the situation its name
suggests: nighttime, when the visible channel is completely useless since there's no sunlight for it to
reflect, yet you still want to distinguish different cloud and fog types. The key physical insight
given is that, at night, the brightness temperature difference between Band 13 and Band 7 can highlight
small water droplets — specifically fog and low cloud, which behave differently from higher, icier
cloud in this particular spectral difference because of how small liquid water droplets versus larger
ice crystals interact differently with these particular infrared wavelengths. The full recipe: Red is
Band 15's brightness temperature minus Band 13's; Green is Band 13's minus Band 7's; and Blue is simply
Band 13's brightness temperature alone. Notice that Red here is defined identically to Red in the Dust
RGB recipe we just covered — both use Band 15 minus Band 13 — it's only the Green channel's definition
that differs between the two products, swapping Band 11 for Band 7. A real, dated example is given:
western Japan, observed at 21:00 UTC on the 3rd of January, 2016, sourced from JMA.

[[SLIDE:36]]

The final topic in this session is looping — not a static enhancement technique at all, but a way of
presenting a whole sequence of enhanced images together over time. The slide gives it in essentially
one line: looping means animating a time series of images, and it's used for monitoring a single
meteorological event as it evolves. There's a small grammar slip in the original slide worth
mentioning only so you're not confused if you see the source material yourself — it uses the singular
word "one" together with the plural word "events" — kept exactly as printed. The underlying idea,
though, is straightforward and important: everything else in this lecture, every curve and every
composite, makes ONE enhanced snapshot easier to read. Looping takes a whole sequence of those
snapshots and plays them back in order, which is how forecasters actually track something like a
typhoon's eye tightening over several hours, or a dust plume spreading outward — a single still image,
however well enhanced, cannot show you motion or evolution, only a sequence of them can.

That wraps up color composites and band math. Before Session 5, check yourself: can you state the
reading key for a VIS-plus-IR composite — what color combination means thick cold cloud, versus warm
low cloud, versus cirrus, versus clear ocean? Can you write down both the SEVIRI and the Himawari AHI
band-math formulas for Dust RGB? And can you explain why Night Microphysics RGB is specifically useful
at night, when VIS imagery provides no information? We've placed a checkpoint of three questions right
at the start of Session 5, covering this session's composite and band-math material. Now let's finish
the lecture with spatial filters and a real look at Python code.

## SESSION 5 (slides 37-44): Spatial filters & Python practice

Checkpoint first: three questions on color composites and band math from Session 4. Pause now if
you'd like to answer them, then let's begin the final session.

[[SLIDE:37]]

Everything from Session 2 through Session 4 has been what this lecture formally calls a point
operation: whatever happens to a pixel's output value depends only on that one pixel's own input
value, nothing else. A diagram on the first slide of this session makes that formal: in a point
operation, only the center pixel, labeled p, enters the mapping — the lecture's own example of a
point operation is exactly the linear stretch we worked through back in Session 2. A spatial
operation works completely differently: instead of looking at just the one center pixel, it looks at
a whole neighborhood around that pixel — specifically, in all the examples this lecture covers, a
3-by-3 block of 9 pixels, numbered 1 through 9, centered on the pixel being updated — and combines
all 9 of those values together to produce one new output value for the center position. The lecture
names three classic examples of spatial operations: mean, median, and something called the Laplacian,
though only mean and median are actually worked through with numbers in this lecture; the Laplacian
is named only as another example of the same general category, a spatial operation, without being
developed further here. This point-versus-spatial distinction sets up the entire rest of this
session, so hold onto it: everything we're about to cover now looks at neighborhoods of 9 pixels at
once, not single pixels in isolation.

[[SLIDE:38]]

The specific spatial operations this lecture develops are two low-pass filters: mean and median. Both
are described in one line each on the slide: mean averages nine pixels — you add up all 9 values in
the 3-by-3 neighborhood and divide by 9. Median selects the fifth of the nine sorted values — you
sort all 9 numbers from smallest to largest and simply take whichever one lands exactly in the middle
position, the 5th out of 9. The slide shows this difference with three real Himawari-8 infrared
images, placed side by side to make the comparison completely concrete. The first image has had
artificial impulse noise added to it — speckled dots scattered across the frame, mimicking the kind
of isolated, erroneous bad pixels that can show up in real sensor data. The second image shows the
result after applying a 3-by-3 mean filter: the image does look smoother overall, but if you look
closely, you can still see faint traces of the original speckle, and importantly, the cloud edges in
this mean-filtered image have become slightly blurred compared to the original. The third image shows
the result of a 3-by-3 median filter instead: the speckle noise has been cleanly, completely removed,
and the cloud edges in this version actually look sharper than in the mean-filtered version. The
slide states the underlying reasons for this difference directly, and they are both worth
understanding, not just memorizing: mean smooths random noise, but can blur cloud boundaries, while
median suppresses isolated spikes, and often preserves sharper edges — and both of those claims are
visually confirmed by comparing the three real images side by side.

Why would these two filters, both averaging the same 9 numbers in some sense, behave so differently?
The key is exactly what each one does with an outlier value — a single pixel whose value is wildly
different from its surroundings, like a bad detector pixel or an isolated noise spike. The mean uses
ALL 9 values equally in its calculation, so a single extreme outlier pulls the average noticeably
toward itself, proportional to how extreme it is — one wildly wrong value among 9 still shifts the
mean by roughly a ninth of its own deviation from the rest. The median, by contrast, only cares about
which value happens to land in the middle sorted position — it doesn't care HOW extreme the smallest
or largest values are, only their rank order. So a single wild outlier, as long as it's still just
one value among 9, typically gets sorted to one extreme end of the list and essentially never becomes
the 5th, middle value — meaning it has essentially zero direct influence on the median's output at
all. That is exactly why median filtering is so good at removing isolated noise spikes while largely
preserving everything else, including sharp edges, which also tend to look like "outliers" relative
to a flat local background, but in a way the median handles much more gracefully than the mean does.

[[SLIDE:39]]

This brings us to the single most concrete, fully-worked exercise in this entire lecture, so let's go
through every number of it very carefully. We're given a real 3-by-3 window of brightness-temperature
values, measured in degrees Celsius. Laid out as a 3-by-3 grid, the values are: top row, minus 40,
minus 42, minus 41; middle row, minus 43, then the center pixel at minus 10, then minus 42; bottom
row, minus 41, minus 40, minus 43. The center value, minus 10 degrees, is explicitly described as an
isolated warm error — notice that minus 10 is dramatically warmer than every single one of its 8
neighbors, all of which sit tightly clustered between minus 40 and minus 43 degrees. This is exactly
the kind of single bad pixel the mean-versus-median comparison we just discussed is designed to
handle.

The lecturer's exercise has three parts, and let's work through each one by hand. Part one: what is
the new center value after applying a mean filter? We need to sum all 9 values and divide by 9. Let's
add them up carefully. The 8 neighboring values are: minus 40, minus 42, minus 41, minus 43, minus 42,
minus 41, minus 40, minus 43. Let's add those 8 together first. Minus 40 plus minus 42 is minus 82.
Minus 82 plus minus 41 is minus 123. Minus 123 plus minus 43 is minus 166. Minus 166 plus minus 42 is
minus 208. Minus 208 plus minus 41 is minus 249. Minus 249 plus minus 40 is minus 289. Minus 289 plus
minus 43 is minus 332. So the 8 neighbors sum to minus 332. Now add in the center value, minus 10:
minus 332 plus minus 10 equals minus 342. That's the sum of all 9 values. Now divide by 9: minus 342
divided by 9 equals minus 38.00 exactly. So after the mean filter, the new center value is minus 38.00
degrees Celsius.

Part two: what is the new center value after applying a median filter instead? We need to sort all 9
values from smallest to largest and take the 5th one. Let's list all 9 values: minus 40, minus 42,
minus 41, minus 43, minus 10, minus 42, minus 41, minus 40, minus 43. Sorting these from smallest,
meaning most negative, to largest: minus 43 appears twice, minus 42 appears twice, minus 41 appears
twice, minus 40 appears twice, and minus 10 appears once. So in sorted order: minus 43, minus 43,
minus 42, minus 42, minus 41, minus 41, minus 40, minus 40, minus 10. Counting positions: position 1
is minus 43, position 2 is minus 43, position 3 is minus 42, position 4 is minus 42, position 5 is
minus 41, position 6 is minus 41, position 7 is minus 40, position 8 is minus 40, position 9, the
largest, is minus 10, the outlier. The 5th position in that sorted list is minus 41. So after the
median filter, the new center value is minus 41.00 degrees Celsius.

Part three, the conceptual payoff: which of these two estimates, minus 38.00 from the mean, or minus
41.00 from the median, is closer to the true neighboring values, and why? To answer that properly, we
need to know what the 8 true neighbors, excluding the known bad outlier, actually average to on their
own. We already added those 8 values up above and got minus 332. Divide minus 332 by 8: that gives
minus 41.5 degrees Celsius — this is our best estimate of what the center pixel's true value probably
should have been, based on its genuine surroundings. Now compare each filter's result against that
minus 41.5 degree benchmark. The median gave minus 41.00, which is off from minus 41.5 by only 0.50
degrees — remarkably close. The mean gave minus 38.00, which is off from minus 41.5 by a full 3.50
degrees — seven times larger an error than the median's. So the median is dramatically closer to the
truth, and the explanation connects directly back to what we discussed earlier: the mean uses all 9
values in its calculation, including the minus 10 outlier, so it gets pulled substantially toward that
single bad value — by exactly the amount needed to shift it from the true-neighbor average of minus
41.5 up to minus 38.00. The median, by contrast, as the 5th value in a sorted list of 9, completely
ignores how extreme that one isolated outlier is — it only had to be the single largest value in the
list to be pushed out to position 9, and once it's there, its exact value, whether minus 10 or minus
100, would have made absolutely no difference to the median's result. Both of these filter
calculations were checked two independent ways in the solution notes — a manual sum-and-sort by hand,
exactly as we just walked through, and NumPy's own mean and median functions run on the same 9
numbers — and both methods agree exactly on both results.

[[SLIDE:40]]

Now we move from the mathematics of filters into actually seeing real Python code that works with
satellite images, starting with how you even load one into memory in the first place. The starter
code given on the slide is short but has two real traps worth understanding, both flagged directly on
the slide itself. The code is: import the Image class from the PIL library, that's Python's Pillow
imaging library; import NumPy as np; then open an image file, convert it to RGB mode with
img equals Image dot open of the filename, dot convert "RGB"; then get its width and height as
nx, ny equals img dot size; and finally convert it into a NumPy array with rgb equals np dot asarray
of img. The two traps, both stated directly on the slide: Pillow's own dot-size property returns
dimensions as width, then height, in that order — width first. But once you convert that same image
into a NumPy array, NumPy's dot-shape property reports dimensions as height, then width, then the
number of color channels — height first, and in a completely different order from Pillow's own
convention. This is a well-known, classic gotcha for anyone who works with both Pillow and NumPy
together: the two libraries simply disagree about which dimension comes first. Get this backwards in
your own code, and you'll either get a confusing crash, or worse, silently transpose your image
without any error at all, rows and columns swapped. The good news, worth noting explicitly, is that
this course's own hands-on practice scripts have already handled this axis-order gotcha correctly, so
if you've worked through that practice code, you've already seen the correct pattern in action.

[[SLIDE:41]]

The next slide revisits something called "Practice number 2 with Python," specifically its subsection
2.1 on satellite images and color enhancement, pointing to a real, specific data source URL at the
Japan Meteorological Agency, used for retrieving Himawari imagery over the Southeast Asia region. This
is worth flagging clearly: this is the exact same URL already used in two of this course's own
hands-on practice exercises — the one comparing Himawari VIS and IR directly, and the one on colour
composites and DN image enhancement. The steps given on this slide are: get an overview of the
Himawari mission; select a specific observation time; download the visible, infrared, and water-vapor
images for one of two Southeast Asia regions, choosing a region that includes some ocean; then open
and display those images using Python. Three specific tasks follow. Task one, color enhancement
combining IR tinted yellow... wait — let's be precise here, since an earlier session already
established the exact tinting convention: this slide's task is IR tinted yellow plus VIS tinted blue,
and it's marked explicitly on the slide as ALREADY DONE — meaning this exact combination has already
been implemented as part of this course's hands-on work. Task two, looking at cloud convection using
VIS mapped to both Red and Green channels together with IR mapped to Blue, is marked as NOT yet done.
Task three is an open homework prompt: read the JMA RGB-composite reference document, and find data
suitable for building a different composite recipe beyond what's already been tried. One important
clarifying note tucked into this slide's documentation: "Practice number 2" as named here, and
"Practice number 2" as it was first introduced back in Lecture 2, are explicitly the SAME practice
exercise, simply introduced in one lecture and then continued and extended in this one — it is not
two separately numbered exercises that happen to share a name by coincidence.

[[SLIDE:42]]

The next slide, labeled Practice 2.2, continues with the same URL and expands the task list: download
Himawari images for one of the two Southeast Asia regions, then practice a whole set of image
enhancements on them — linear shift, linear contrast at both high and low ends, the ZA curve, the MB
curve, the BD curve, and color enhancement generally. Let's be precise about what has, and hasn't,
actually been built here, because this slide's documentation is admirably specific about it. "Linear
contrast" in this context refers to exactly the phi-of-DN three-piece formula we derived and worked by
hand back in Session 2, on slides 12 and 13 — and that formula, together with the ZA curve, has indeed
already been implemented on real images in this course's own hands-on practice work. The full MB and
BD curves, however, have NOT yet been fully implemented — and the reason given is specific and
important: the BD curve only has the four official breakpoint rows we read together earlier in this
lecture, which is not nearly enough data to reconstruct a complete color lookup table covering the
full input range, and MB has no breakpoint table given at all anywhere in this lecture, so there is
genuinely no numeric data available yet from which to build it in code.

[[SLIDE:43]]

The next slide is largely illustrative, referencing NOAA OSPO's full set of Imagery Enhancement
Tables, without presenting any new numeric table beyond the four-row BD excerpt we already covered.
It does carry one more piece of content worth reading carefully, though: an open-ended homework
prompt, given to you exactly as stated in the original lecture material: after class, do image
enhancement for at least five curves, with suggested example channels including water vapor, visible,
and infrared. There's no fixed, single numeric answer to this homework prompt — it's genuinely open.
What IS worth noting is how this connects to everything we've just been discussing: the practice work
already completed in this course currently covers exactly two curves — the phi-of-DN linear contrast
formula and the ZA curve — applied across two bands, visible and infrared. Reaching the stated goal of
"at least five curves" would mean adding implementations of MB and BD, wherever enough breakpoint data
genuinely exists to do so properly, plus bringing in a water-vapor channel that hasn't been used in
this specific enhancement context yet either.

[[SLIDE:44]]

We close this lecture with the single most fully legible piece of code in the whole deck — genuinely
complete and readable, in explicit contrast to an earlier, blurred classroom photograph of similar
code for the ZA scheme that this course's materials deliberately left untranscribed rather than guess
at. Let's read through this code line by line, the way you would if you were actually about to run it
yourself. First, two comment lines explaining the purpose: to open a Himawari image, and to perform a
specific image enhancement called linear shifting. Then the imports: NumPy as np, and the Image class
from PIL. Then the image is opened: img underscore org equals Image dot open, given a specific file
path, "org_pic/se1_b13_0040_20201027.jpg" — notice the filename itself encodes real information,
Southeast Asia region 1, Band 13, time 0040, date the 27th of October, 2020 — then img underscore org
dot show is called, which simply displays the original, unenhanced image for comparison. Next, the
image's dimensions are read using np dot size of img underscore org, into variables nx and ny — and
then, this is an important detail, the pixel data itself is NOT converted into a NumPy array directly;
instead, r2pix equals img underscore org dot load, which is Pillow's own pixel-accessor object, giving
you direct indexed access to individual pixels without a full array conversion first.

Then comes the actual enhancement loop, with a comment reading: "to make a linear enhancement to the
darker side." An output array called ln underscore up is created, filled with zeros, sized nx by ny,
using an 8-bit unsigned integer data type. Then a nested loop runs over every x-coordinate from 0 to
nx, and within that, every y-coordinate from 0 to ny. For each pixel position, the new value is
computed as: the minimum of 255, and the original pixel's green channel value — accessed as r2pix at
position ix, iy, index 1, since index 0 would be red, index 1 is green, index 2 would be blue — plus
55. After the loop finishes, the array's axes get rearranged with np dot rollaxis, then it's converted
back into a proper image object with Image dot fromarray, saved to a new output file path, and finally
displayed with dot show, letting you compare the brightened result directly against the original image
you displayed at the very start.

Let's state the actual mathematical transformation this code implements, in the same compact form we
used for every other curve in this lecture: it is minimum of 255, and B13 plus 55. In words: take Band
13's value, add 55 to it, but clip the result at 255 so it never overflows the valid 8-bit range. This
brightens the infrared Band 13 channel by up to 55 digital numbers, with that ceiling clip at 255
preventing any wraparound or overflow error. It's worth being precise about terminology here, since
this lecture has been careful about it throughout: this is a linear SHIFT, not a linear STRETCH. A
shift, as implemented here, simply adds a constant offset to every value, uniformly moving the whole
brightness range up or down together, while a stretch, like the phi-of-DN formula from Session 2,
changes the SLOPE of the mapping, spreading some parts of the range out while compressing others.
Shifting moves everything together; stretching changes how much different parts of the range get
magnified relative to each other.

It's worth noting, purely as a logical extension of this same code structure and not as a new fact
from the slide, what the mirror-image operation would look like. The code we just walked through
brightens the image by adding 55 and clipping at a ceiling of 255. If instead you wanted to darken the
image — shifting the whole brightness range down rather than up — the natural, symmetric change would
be to subtract 55 instead of adding it, and to clip at a floor of 0 instead of a ceiling of 255, since
you can't have a negative digital number any more than you can exceed 255 in 8-bit storage. That
mirrored version isn't shown anywhere in this lecture's slides, so treat it as a reasonable inference
from the given code's structure, not as a second piece of verified lecture content — but it's a useful
way to confirm you've actually understood WHY the code does what it does, rather than just being able
to recite the one direction it happens to demonstrate.

There's one more small piece of forensic value in this code, worth mentioning because it's a good
example of careful, honest sourcing practice that this whole course tries to model. This fully legible
code confirms the specific variable name "r2pix" — the pixel-accessor object returned by dot-load — as
the same variable name that was used for a different, much harder-to-read piece of code, for the ZA
enhancement scheme, that had only been seen previously in a blurred classroom photograph. That earlier,
blurred code was correctly left untranscribed in this course's materials rather than guessed at, exactly
because the text wasn't reliably legible. This clean, fully legible example now independently supports
that the earlier guess at that variable name would likely have been a reasonable one — but, and this
distinction matters for how carefully this course treats its sources, that support does NOT retroactively
make the earlier, blurred code itself a verified, trustworthy transcription. The two pieces of code
remain separately sourced: one confirmed and fully transcribed, the other still properly left as an
unconfirmed photograph.

And that brings us to the end of Lecture 3 on Image Enhancement. Let's recap the full arc of what we've
covered across all five sessions. We started with radiometric resolution — how many distinguishable
gray shades a sensor and a display can represent, built from the simple doubling rule of 2 to the n,
and how to read a histogram's shape to judge an image's brightness and contrast. We then built three
generic point-operation enhancement techniques from first principles: the piecewise linear stretch,
gamma correction's smooth power-law curve, and histogram equalization's data-driven redistribution of
contrast. We then met three named, purpose-built curves that real meteorologists use operationally —
ZA, BD, also known as the Dvorak Hurricane Curve, and MB — each a different trade-off for making a
tropical cyclone's eye and cold cloud shield stand out. We moved into color, covering RGB composites
built from one or several channels, including the VIS-plus-IR yellow-and-blue composite you've
already implemented in this course's own practice work, and two genuine band-math products, Dust RGB
and Night Microphysics RGB. And finally, we covered spatial filtering — the mean and median filters,
and exactly why the median so dramatically outperforms the mean at removing a single isolated bad
pixel — before finishing with real, working Python code for loading and linearly shifting a Himawari
image.

Before you close out this part, make sure you can do each of these without looking anything up: derive
the 2-to-the-n radiometric-resolution rule, derive the three-piece linear stretch formula and compute
it for a given input, state the direction gamma pushes an image for gamma above and below 1, name all
three user-defined curves and what each is designed to highlight, state the VIS-plus-IR composite's
color reading key, write out the Dust RGB band-math formula for either SEVIRI or Himawari AHI, and
explain why a median filter resists a single outlier so much better than a mean filter does. There is
one more checkpoint ahead of you before we close: five more multiple-choice questions covering filters
and this course's own practice exercises, followed by three longer, essay-style questions for further
practice, pulling together the linear stretch derivation, the mean-versus-median reasoning, and the
three named curves, for you to work through at your own pace. Let's close with one final, rapid-fire restatement of every formula and rule from this lecture, back
to back, exactly as a last-minute exam review would run through them — if any one of these doesn't
immediately make sense when you hear it, that's your signal for exactly which part of this part to
replay. Radiometric resolution: an n-bit sensor gives 2 to the n distinguishable levels — 8 bits gives
256, 11 bits gives 2,048, 12 bits gives 4,096, 14 bits gives 16,384. Histogram reading: mass pushed
toward 0 or 255 means mostly dark or mostly bright; a narrow cluster means low displayed contrast, a
wide spread means high displayed contrast. The linear stretch: phi of DN is 0 below the lower
breakpoint, rises linearly with slope equal to output range over input range between the two
breakpoints, and is clamped at the maximum output above the upper breakpoint — with our worked
example, breakpoints at 50 and 200, giving f of 30 equals 0, f of 125 equals 127.5, f of 180 equals
221.0, and f of 220 equals 255. Gamma correction: s equals r to the power of gamma, with gamma less
than 1 brightening and expanding dark tones, gamma greater than 1 darkening and expanding bright
tones, and gamma equal to 1 leaving the image unchanged — at r equals 0.5, gamma 0.45 gives 0.7320,
gamma 1 gives 0.5000, and gamma 2.2 gives 0.2176. Histogram equalization: s equals 255 times the
quantity F of r minus F sub min, divided by 1 minus F sub min, rounded to the nearest integer — in our
worked example this took a narrow input spread of standard deviation 11.8 and expanded it to a
standard deviation of 75.4. The three named curves: ZA darkens warm areas and brightens cold areas,
with breakpoints 0, 50, 100, 200, 225, 255 mapping to 0, 0, 100, 200, 255, 255; BD, the Dvorak
Hurricane Curve, uses sharp, officially tabulated brightness-to-RGB jumps to flag a tropical cyclone's
eye against its cold cloud shield; and MB, Modified Brightness, uses a user-defined threshold below
minus 35 degrees Celsius to highlight cold cloud tops, preferred for tropical cyclone monitoring.
Color composites: VIS tinted yellow plus IR tinted blue gives yellow-gray for warm low cloud, white to
gray for thick cold cloud, gray-blue for cirrus, and blue for clear ocean. Band math: Dust RGB, on
Himawari AHI, is Red equals Band 15 minus Band 13, Green equals Band 13 minus Band 11, Blue equals
Band 13; Night Microphysics RGB keeps the same Red and Blue but changes Green to Band 13 minus Band 7.
And finally, spatial filtering: the mean uses all 9 values in a 3-by-3 window and gets pulled toward
outliers, while the median takes only the 5th of 9 sorted values and effectively ignores a single
isolated outlier — in our worked example, a true neighboring average of minus 41.5 degrees was
matched almost exactly by the median's minus 41.00, while the mean was pulled all the way to minus
38.00, three and a half degrees off.

That's the end of Part 3. In Part 4, we
move on to the next lecture in this course. See you there.
