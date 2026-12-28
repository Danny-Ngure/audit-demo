The twelve findings
===================

Findings from the audit of ``before.html``, ordered by severity. Nine
concern accessibility and three concern loading performance.

Totals: **3 critical, 4 serious, 5 moderate.**

Critical
--------

.. list-table::
   :header-rows: 1
   :widths: 10 30 60

   * - ID
     - Finding
     - Detail
   * - A11Y-01
     - Page language not declared
     - ``<html>`` carries no ``lang``. A screen reader falls back to the
       user's default voice, which mispronounces the content.
       :wcag:`language-of-page` 3.1.1.
   * - A11Y-02
     - Form controls without labels
     - 4 of 4 controls rely on placeholder text alone.
       :wcag:`labels-or-instructions` 3.3.2, :wcag:`name-role-value` 4.1.2.
   * - A11Y-03
     - Control not reachable by keyboard
     - A ``<div>`` with an ``onclick`` handler. Not focusable, not
       announced as a control. :wcag:`keyboard` 2.1.1.

Serious
-------

.. list-table::
   :header-rows: 1
   :widths: 10 30 60

   * - ID
     - Finding
     - Detail
   * - A11Y-04
     - Text below contrast minimum
     - 8 failures, worst at 2.08:1 against a required 4.5:1.
       :wcag:`contrast-minimum` 1.4.3.
   * - A11Y-05
     - Images without text alternatives
     - 3 of 3 images lack ``alt``. :wcag:`non-text-content` 1.1.1.
   * - A11Y-06
     - Focus indicator removed
     - ``outline: none`` with no replacement. Keyboard users cannot see
       where they are. :wcag:`focus-visible` 2.4.7.
   * - PERF-01
     - Render-blocking script in the head
     - A synchronous ``while`` loop occupying the main thread for roughly
       380ms before first paint.

Moderate
--------

.. list-table::
   :header-rows: 1
   :widths: 10 30 60

   * - ID
     - Finding
     - Detail
   * - A11Y-07
     - Heading level skipped
     - Sequence runs ``1,4,4,4,4,4``. :wcag:`headings-and-labels` 2.4.6,
       :wcag:`info-and-relationships` 1.3.1.
   * - A11Y-08
     - Link text not descriptive
     - "Click here" conveys nothing in a list of links.
       :wcag:`link-purpose-in-context` 2.4.4.
   * - A11Y-09
     - No landmarks or skip link
     - No ``header``, ``nav`` or ``main``, and no way to skip repeated
       navigation. :wcag:`bypass-blocks` 2.4.1.
   * - PERF-02
     - Images without intrinsic dimensions
     - 3 of 3 images lack ``width`` and ``height``, so the browser cannot
       reserve space and content shifts as they load.
   * - PERF-03
     - Content injected after load
     - A banner is inserted roughly 700ms after load, moving everything
       below it.

.. important::

   **PERF-02 and PERF-03 were raised from code inspection, not measured.**
   Cumulative Layout Shift returned no entries in the test environment, so
   the layout shift these describe is predicted from the markup rather than
   observed. They are listed because the mechanism is visible in the source,
   and labelled because the evidence is weaker than for the other ten.
