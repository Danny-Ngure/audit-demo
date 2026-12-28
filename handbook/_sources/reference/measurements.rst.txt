Measured figures
================

Conditions
----------

.. list-table::
   :widths: 30 70

   * - Date
     - 28 December 2026
   * - Browser
     - Chromium
   * - Server
     - Local HTTP server, both pages served identically
   * - Machine
     - Single laptop, no throttling applied
   * - Runs
     - Three per page, median reported

Accessibility counts
--------------------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Check
     - Before
     - After
     - Checked
   * - Images missing ``alt``
     - 3
     - 0
     - 3
   * - Images without dimensions
     - 3
     - 0
     - 3
   * - Form controls without a label
     - 4
     - 0
     - 4
   * - Contrast failures
     - 8
     - 0
     - 22
   * - Keyboard-unreachable controls
     - 1
     - 0
     - --
   * - Vague link text
     - 1
     - 0
     - --
   * - Heading-level skips
     - 1
     - 0
     - --
   * - ``:focus-visible`` rules present
     - 0
     - 4
     - --

Heading sequences
-----------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Page
     - Sequence
   * - ``before.html``
     - ``1,4,4,4,4,4``
   * - ``after.html``
     - ``1,2,3,2,2,2``

Timings
-------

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
   * - First contentful paint
     - 556ms
     - 160ms
     - -396ms

Not captured
------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Metric
     - Status
   * - Largest Contentful Paint
     - No entries returned in this environment. Not measured.
   * - Cumulative Layout Shift
     - No entries returned in this environment. Not measured.
   * - Interaction to Next Paint
     - Requires real interaction. Not measured.

These three are absent rather than zero. A reader who assumed a blank cell
meant a perfect score would be wrong, which is why they are listed
explicitly.
