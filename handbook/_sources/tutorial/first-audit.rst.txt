Your first audit
================

By the end of this you will have audited a real page and produced three
numbers you can defend. It takes about twenty minutes and needs nothing
but a browser.

We will audit the deliberately broken page at
``https://danny-ngure.github.io/audit-demo/before.html``. Using a page with
known faults means you can check your own work: if you find nothing, your
method is wrong rather than the page being clean.

Open the page and the console
-----------------------------

Open the page in Chrome or Firefox, then open developer tools with ``F12``
and select the **Console** tab. Everything in this tutorial is typed there.

Step 1: find images with no text alternative
--------------------------------------------

Paste this and press Enter:

.. code-block:: javascript

   [...document.images].filter(i => !i.alt).length

You should get ``3``. Three images on this page have no ``alt`` attribute,
so a screen reader announces nothing useful in their place.

Now look at what they are:

.. code-block:: javascript

   [...document.images].filter(i => !i.alt).map(i => i.src)

Step 2: find form controls with no label
-----------------------------------------

.. code-block:: javascript

   [...document.querySelectorAll('input, select, textarea')]
     .filter(el => !el.labels?.length && !el.getAttribute('aria-label'))
     .length

You should get ``4``. These fields use placeholder text instead of labels.
Placeholder text vanishes as soon as someone types, and is not reliably
announced. :doc:`../explanation/why-labels` explains why this is a
correctness problem and not a style preference.

Step 3: check the heading sequence
-----------------------------------

.. code-block:: javascript

   [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')]
     .map(h => +h.tagName[1]).join(',')

You should get ``1,4,4,4,4,4``. The page jumps from a level 1 heading
straight to level 4. Someone navigating by headings cannot tell whether
those level 4 headings are subsections of something they missed.

Step 4: measure when the page painted
--------------------------------------

.. code-block:: javascript

   performance.getEntriesByType('paint')
     .map(p => p.name + ': ' + Math.round(p.startTime) + 'ms')

On the broken page this reports first contentful paint at roughly 556ms. A
``while`` loop in the ``<head>`` blocks the main thread for about 380ms
before anything can be drawn.

Step 5: compare against the fixed page
---------------------------------------

Open ``after.html`` and run all four snippets again. You should see
``0``, ``0``, ``1,2,3,2,2,2`` and a first contentful paint near 160ms.

What you just did
-----------------

You established a baseline, changed nothing, and measured a second page
against the same four checks. That comparison is the entire method. The
:doc:`../how-to/index` section covers each check in more depth, and
:doc:`../reference/findings` lists all twelve findings from the full audit.

One caution before you use this on a real site: the timing figures are lab
measurements from your machine. They are not Core Web Vitals, and
:doc:`../explanation/lab-versus-field` explains why that distinction will
matter the first time a client asks.
