Measure loading performance
===========================

Produce comparable timings for a page before and after a change.

Run the check
-------------

.. code-block:: javascript

   const n = performance.getEntriesByType('navigation')[0];
   const paint = performance.getEntriesByType('paint');
   ({
     responseEnd: Math.round(n.responseEnd),
     domContentLoaded: Math.round(n.domContentLoadedEventEnd),
     firstContentfulPaint: Math.round(
       paint.find(p => p.name === 'first-contentful-paint')?.startTime ?? -1
     )
   })

What each number means
----------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Figure
     - Meaning
   * - ``responseEnd``
     - The last byte of the document arrived. Network, not rendering.
   * - ``domContentLoaded``
     - HTML parsed and deferred scripts ran. Blocking scripts land here.
   * - ``firstContentfulPaint``
     - The first text or image was painted. What a visitor sees first.

Make the comparison fair
-------------------------

A timing you cannot reproduce is not evidence. Before you record anything:

#. Serve both pages the same way. Comparing a local file against a live
   site measures your network, not your change.
#. Use a fresh private window so the cache state matches.
#. Run each page three times and keep the median, not the best run.
#. Close other tabs. A video playing elsewhere moves these numbers.

Worked result
-------------

Measured in Chromium over a local server, median of three runs:

.. list-table::
   :header-rows: 1
   :widths: 40 20 20 20

   * - Figure
     - Before
     - After
     - Change
   * - ``responseEnd``
     - 16ms
     - 34ms
     - +18ms
   * - ``domContentLoaded``
     - 433ms
     - 84ms
     - -349ms
   * - ``firstContentfulPaint``
     - 556ms
     - 160ms
     - -396ms

``responseEnd`` got slightly worse, and that is worth saying out loud rather
than hiding: the fixed page sends a little more markup. The gain comes from
unblocking the main thread, not from a smaller document.

.. warning::

   These are lab measurements. They are **not** Core Web Vitals, and you
   should not describe them as such. See
   :doc:`../explanation/lab-versus-field`.
