#!/usr/bin/env python3
"""
--- Day 1: Dusty Shed ---

"So, you know how we've been having such bad weather?"
The Elf's hat is almost blown off her head as she leads you further into the
outskirts of the North Pole complex. "The planes haven't been able to fly for a
while, which means we're getting quite low on supplies. If we don't get new parts
soon, we won't have time to make all the presents for Christmas!"

She leads you around a corner and toward a building you've never been inside. "Of
course, we haven't always used planes." You almost trip over a long piece of metal
as she slowly pushes open a rusty door on the side of the building. It takes your
vision a few moments to adjust to the darkness; at first, all you can make out is
dust and cobwebs.

"That brings us to our backup plan." You finally manage to resolve the large
machine in the middle of the room: it's a giant Christmas train! Elves are
hurriedly cleaning, organizing, loading, and otherwise preparing the train for
immediate departure.

The Elf carefully leads you through the chaos. "There's an old rail network that
reaches enough of the important facilities near here to get us what we need, if
you're quick." Clearly, the Elves have already decided that you will be going on
this mission.

To save Christmas, the Elves need you to return with the supplies they need by
December 12th.

There are only six more types of things that the Elves need to find and load on
the train before it can depart. All of the crates, tanks, boxes, and bins are
labeled with the ID number of the type of thing they contain; the Elves have even
found a list of each container's ID number (your puzzle input) for you to
reference.

Unfortunately, although there was clearly a careful inventory management system at
work here once, those records seem to have been lost, and so nobody remembers what
each ID actually means.

You approach a group of Elves searching for the contraptions, gizmos, and
apparatuses. They have had no luck searching through the hundreds of crates, but
one of the Elves seems to recall that they used to have a lot of apparatuses and
gizmos and contraptions.

Analyze your list of IDs. What do you get if you multiply together the three IDs
which appear most often?

--- Part Two ---
That worked perfectly! The Elves quickly locate all the contraptions, apparatuses,
and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the
remaining three types of things they need: thingamabobs, thingamajigs, and screws.
One of the Elves vaguely recalls her grandfather complaining about how he had to
walk all the way across the shed every time he needed a thingamajig, thingamabob,
or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the
example list above, the three least common IDs are 45, 78, and 55; these multiply
together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?
"""

from collections import Counter
from functools import reduce

import pytest

from common import easy_in, normal_in


def multiply_most_common(n: int, values: list) -> int:
    cnt = Counter(values)
    result = reduce(lambda x, y: x * y[0], cnt.most_common(n), 1)
    return result


def multiply_least_common(n: int, values: list) -> int:
    cnt = Counter(values)
    result = reduce(lambda x, y: x * y[0], cnt.most_common()[-n:], 1)
    return result


def test_easy():
    print()

    values = list(map(int, easy_in(1).split()))
    assert multiply_most_common(3, values) == 186_276

    print()


def test_normal():
    print()

    values = list(map(int, normal_in(1).split()))
    assert multiply_most_common(3, values) == 261_880_080

    print()


def test_easy_two():
    print()

    values = list(map(int, easy_in(1).split()))
    assert multiply_least_common(3, values) == 193_050

    print()


def test_hard():
    print()

    values = list(map(int, normal_in(1).split()))
    assert multiply_least_common(3, values) == 80_366_627

    print()


if __name__ == "__main__":
    print(__doc__)
    pytest.main()
