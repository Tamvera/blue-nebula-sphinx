Blue Nebula Theme
=================

Welcome to **Blue Nebula**, a modern dark Sphinx theme with neon blue tones and a splash of green.

.. contents:: On this page
   :local:
   :depth: 2

Getting Started
---------------

Install the theme as a Python package and set ``html_theme = "blue_nebula"`` in your ``conf.py``.

Configuration
~~~~~~~~~~~~~

.. code-block:: python

   html_theme = "blue_nebula"
   html_theme_options = {
       "nosidebar": False,
       "navigation_depth": 4,
   }

Code Example
------------

Python snippet with full syntax highlighting:

.. code-block:: python

   from dataclasses import dataclass, field
   from typing import Optional

   @dataclass
   class Nebula:
       """A luminous cloud of gas and dust."""

       name: str
       distance_ly: float
       color: str = "blue"
       tags: list[str] = field(default_factory=list)

       def describe(self) -> str:
           return f"{self.name} is {self.distance_ly:,.0f} light-years away."

   n = Nebula("Orion", 1_344, color="teal", tags=["emission", "star-forming"])
   print(n.describe())  # Orion is 1,344 light-years away.

Shell commands:

.. code-block:: bash

   pip install blue-nebula-sphinx
   sphinx-build -b html docs/ docs/_build/html

Admonitions
-----------

.. note::

   This is a **note** admonition — useful for extra context.

.. tip::

   Green-accent **tip** blocks stand out without being alarming.

.. warning::

   Use **warning** for things the reader should be careful about.

.. danger::

   **Danger** blocks are reserved for critical information.

.. important::

   This is an **important** admonition in purple.

Tables
------

.. list-table:: Token Reference
   :header-rows: 1
   :widths: 20 20 60

   * - Token
     - Color
     - Usage
   * - ``--neon-blue``
     - ``#00aaff``
     - Links, headings, keywords
   * - ``--neon-green``
     - ``#00e5a0``
     - Strings, h3, tips, accents
   * - ``--text-primary``
     - ``#d0dff5``
     - Body text
   * - ``--bg-content``
     - ``#0f1219``
     - Page background

API Reference
-------------

.. function:: make_nebula(name, distance)

   :param str name: Common name of the nebula.
   :param float distance: Distance in light-years.
   :returns: A new :class:`Nebula` instance.
   :rtype: Nebula

   .. versionadded:: 0.1.0

.. class:: Nebula(name, distance_ly, color='blue')

   Represents a nebula in the catalogue.

   .. attribute:: name
      :type: str

      Human-readable name.

   .. method:: describe() -> str

      Return a formatted description string.

      .. deprecated:: 0.2.0
         Use ``str(nebula)`` instead.

Inline Elements
---------------

Here is some ``inline code``, a :kbd:`Ctrl+Shift+P` keyboard shortcut,
and a link to `Sphinx documentation <https://www.sphinx-doc.org>`_.

Subpage
~~~~~~~

This demonstrates nested heading levels. Lorem ipsum dolor sit amet,
consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore
et dolore magna aliqua.

Deeper Level
^^^^^^^^^^^^

Even deeper nesting is supported. Use heading levels sparingly.
