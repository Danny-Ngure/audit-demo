Check colour contrast
=====================

Find text that fails the :wcag:`contrast-minimum` 1.4.3 contrast threshold.

Run the check
-------------

Paste this into the browser console on the page you are auditing:

.. code-block:: javascript

   function lum(c) {
     const [r,g,b] = c.match(/\d+/g).slice(0,3).map(v => {
       v = v/255;
       return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4);
     });
     return 0.2126*r + 0.7152*g + 0.0722*b;
   }
   function ratio(a, b) {
     const [x,y] = [lum(a), lum(b)].sort((p,q) => q-p);
     return (x + 0.05) / (y + 0.05);
   }
   [...document.querySelectorAll('*')]
     .filter(el => el.children.length === 0 && el.textContent.trim())
     .map(el => {
       const s = getComputedStyle(el);
       let bg = s.backgroundColor, p = el;
       while (bg === 'rgba(0, 0, 0, 0)' && p.parentElement) {
         p = p.parentElement;
         bg = getComputedStyle(p).backgroundColor;
       }
       return { text: el.textContent.trim().slice(0,30),
                r: +ratio(s.color, bg).toFixed(2) };
     })
     .filter(x => x.r < 4.5)

Read the result
---------------

Each entry is a piece of text below the threshold. An empty array means
every text node you checked passed.

.. list-table::
   :header-rows: 1
   :widths: 40 20 40

   * - Text
     - Minimum ratio
     - Where it applies
   * - Body text
     - 4.5:1
     - Anything under 18pt, or under 14pt bold
   * - Large text
     - 3:1
     - 18pt and over, or 14pt bold and over
   * - Interface components
     - 3:1
     - Borders and focus indicators that convey state

Known limits of this check
---------------------------

Read these before reporting a result to anyone.

- It walks up the tree for a background colour. Text over a **background
  image or a gradient** gets the wrong answer, and you must check those by
  eye.
- It uses the computed colour at the moment you run it. Text that changes
  on hover or focus is not covered.
- It applies the 4.5:1 threshold to everything, so **large text is reported
  as failing when it may legitimately pass** at 3:1. Check the font size
  before treating a near-miss as a genuine failure.

Worked result
-------------

On ``before.html`` this reports eight failures, the worst at 2.08:1. On
``after.html`` it reports none across 22 text nodes, the lowest surviving
ratio being 5.02:1.
