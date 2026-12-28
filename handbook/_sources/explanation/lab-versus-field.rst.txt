Lab measurements are not Core Web Vitals
=========================================

This is the most common error in web performance reporting, and it is worth
understanding properly rather than simply avoiding.

Two different kinds of number
-----------------------------

A **lab measurement** is taken by you, on your machine, at a moment you
chose. You control the network, the browser and the cache. It is
reproducible, which is what makes it useful for comparing a page against
itself.

**Field data** is collected from real visitors on their own devices and
connections, over time. You control none of it. It is not reproducible, and
it is the only thing that describes what people actually experience.

Core Web Vitals are field data. Specifically, each metric is assessed at the
**75th percentile of real user data gathered over a rolling 28-day window**.
The percentile matters: it means a quarter of your visitors had a worse
experience than the number you are looking at.

Why the distinction has teeth
-----------------------------

A lab measurement cannot pass or fail Core Web Vitals, because it is not
the same kind of measurement. The usual phrasing, "we improved your Core Web
Vitals to 160ms", is wrong in three ways at once: it names a field metric,
reports a single lab run, and implies a threshold was cleared.

The practical consequences:

- **It is checkable.** Anyone can open the Chrome User Experience Report and
  see that your claim does not correspond to the field data.
- **It sets an expectation you do not control.** A page that paints quickly
  on your laptop may be slow for someone on a congested mobile network. If
  you promised a Core Web Vitals outcome, that gap is now your problem.
- **It conceals the metrics you did not capture.** Largest Contentful Paint
  and Cumulative Layout Shift returned no entries in this environment. A
  report that says "Core Web Vitals" while silently omitting two of the
  three is making a claim it has not tested.

What to say instead
-------------------

State the method and let the figure stand on it:

   First contentful paint fell from 556ms to 160ms, measured in Chromium
   over a local server, median of three runs. This is a lab measurement
   and predicts rather than reports field performance.

This is longer and it is weaker. It is also true, and it survives the first
competent question.

When field data is the right answer
------------------------------------

If a client's question is "are my Core Web Vitals passing?", a lab run
cannot answer it. The honest route is the Chrome User Experience Report,
which publishes field data for sites with enough traffic, or a real-user
monitoring script collecting it directly. Lab measurements tell you whether
a change helped. Field data tells you where you stand.
