Why placeholder text is not a label
====================================

Using placeholder text in place of a ``<label>`` is the most common
accessibility fault on small business websites, and it is usually a design
decision rather than an oversight. A form with floating grey hints inside
the fields looks cleaner than one with text above every input.

Understanding why it fails makes the conversation with a client easier,
because the answer is not "a rule says so".

The text disappears exactly when it is needed
----------------------------------------------

A placeholder vanishes as soon as the field has content. Someone filling in
a long form, interrupted, returning to it, now sees several filled fields
and no indication of what any of them were. The information was present only
while it was least needed.

This affects everyone, which is worth saying plainly: it is not a
minority concern. It is simply more severe for some people than others.

Assistive technology treats it as a hint, not a name
-----------------------------------------------------

An element's **accessible name** is what a screen reader announces. A
``<label for="...">`` sets it. A placeholder does not reliably, and support
varies between browsers and screen readers. Where it is announced at all, it
may be read as a hint after the field type, or not at all.

:wcag:`name-role-value` 4.1.2 requires that every interface component has a
name that assistive technology can determine. A field whose only
identification is a placeholder does not reliably have one.

The target gets smaller
-----------------------

A real label is clickable: clicking it focuses the field. That extra target
area matters for anyone with a tremor, using a touch screen, or working on a
small display. Removing the label removes the target.

What to do instead
------------------

Use a visible ``<label>`` with a ``for`` attribute matching the input's
``id``. If the design genuinely cannot accommodate visible labels, the next
best option is ``aria-label``, which gives assistive technology a name while
leaving the visual design alone. It does not solve the disappearing-hint
problem or the click target, so it is a compromise rather than a fix.

Keep the placeholder as well if it helps. A placeholder showing an example
format alongside a label naming the field is genuinely useful. The fault is
the placeholder doing the label's job, not the placeholder existing.
