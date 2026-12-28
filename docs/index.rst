Web Audit Handbook
==================

How I audit a small business website for accessibility and loading
performance, written up so that someone else can repeat it and get the same
numbers.

This handbook is organised along `Diataxis <https://diataxis.fr/>`_ lines.
The four sections below answer four different questions, and keeping them
apart is deliberate:

.. list-table::
   :header-rows: 1
   :widths: 22 28 50

   * - Section
     - Answers
     - Read it when
   * - Tutorial
     - "Teach me."
     - You have never audited a page and want to be walked through one.
   * - How-to guides
     - "How do I do X?"
     - You know what you are doing and need the steps for one task.
   * - Reference
     - "What are the facts?"
     - You need a finding, a threshold or a measured figure.
   * - Explanation
     - "Why is it like this?"
     - You want to understand why a check exists before trusting it.

The worked example this handbook is built on is published at
`danny-ngure.github.io/audit-demo <https://danny-ngure.github.io/audit-demo/>`_:
a deliberately broken page, a fixed twin, and the audit written from the
measured difference between them.

.. toctree::
   :maxdepth: 2
   :caption: Contents

   tutorial/first-audit
   how-to/index
   reference/index
   explanation/index

A note on what this handbook does not claim
-------------------------------------------

Every figure here was measured on one machine, in one browser, over a local
server. That makes them lab measurements. They are useful for comparing a
page against itself before and after a change, and they are not a substitute
for field data. :doc:`explanation/lab-versus-field` sets out the difference
and why conflating the two is the most common error in this area.
