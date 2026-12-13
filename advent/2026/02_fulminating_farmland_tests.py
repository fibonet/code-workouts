#!/usr/bin/env python3
"""
--- Day 2: Fulminating Farmland ---
You ride the train to its first stop: a large farm surrounded by fields. The Elves
explain that you're not actually here for anything the farm grows; apparently,
this farm also collects thunder from passing storms. This explains the surprisingly
rumbly crates being loaded onto the train.

In an attempt to distance yourself from the noise, you take a walk and explore
some of the farm. After a few minutes, you come across some Elves tinkering with
an interesting-looking robot.

From a brief conversation, you learn that the robot's job is to follow a long
series of colorful waypoints, automatically watering, fertilizing, and weeding
as it travels. The Elves are trying to figure out how far the robot's current
program will take it.

The waypoints appear in a repeating pattern of six colors:
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
The robot starts at a red waypoint. So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

The robot has a program (your puzzle input) which tells it which color of waypoint
to go to next. The robot always goes to the very next waypoint of the indicated
color. So, if the robot were at a red waypoint, an instruction of o would cause
it to travel a distance of 1 (to the waypoint directly in front of it), while an
instruction of r would cause it to travel a distance of 6 before it found the next
red waypoint.

For example, using ^ to mark the robot's current position, suppose the robot had
a program of obbvb:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint
After these instructions, the robot has traveled a total distance of 16.

Here are a few more examples:

A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.

However, the robot's actual program is much longer. Starting at a red waypoint,
what distance would the program cause the robot to travel?


--- Part Two ---
Unfortunately, you've confirmed the Elves' suspicions: this program simply won't
take the robot far enough.

The Elves would just give the robot a longer program, but some of the keys on
their keyboard are broken, so they can't type the letters they need. The only
thing they can do is rearrange the colors in the existing program.

However, they do know a trick for making the robot travel long distances. Whenever
the robot is about to move, it should always get the instruction that would cause
it to move the furthest. So, if the robot is at an orange waypoint, it would be
best if the robot's next instruction were o (for distance 6); if there aren't any
o instructions left, the next-best instruction would be r (for distance 5), and
so on.

So, your job is to rearrange the colors in the robot's program so that each color
causes the robot to move as far as possible. For example, suppose the robot had
an initial program of rybryb:

The robot starts at a red waypoint.
The first instruction in the rearranged program could be r (distance 6), y (distance 2),
or b (distance 4), so the first instruction should be r.
The next instruction could again be r (distance 6), y (distance 2), or b (distance 4),
so the next instruction should be r.
Next, there are no more r instructions left to use; the options are y (distance 2)
or b (distance 4). So, the next instruction should be b.
Now, the options are b (distance 6) or y (distance 4), so the next instruction
should again be b.
Finally, the only instructions left are all y, so the last two instructions will
both be y (distance 4, then distance 6).
So, the program rybryb could be rearranged into rrbbyy, giving a total distance
of 32.

Here are a few more examples:

The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
The program groovyyoyo could be rearranged for a total distance of 55.
The program roygbvroygbvroygbv could be rearranged for a total distance of 103.

Use the Elves' trick to rearrange the instructions in the program. Starting at a
red waypoint, what distance would the rearranged program cause the robot to travel?
"""

from collections import Counter, deque
from itertools import cycle
from operator import itemgetter
from typing import Iterator

from common import easy_in, normal_in


def walk(field: Iterator, to: str):
    steps = 1
    while (p := next(field, False)) and p != to:
        steps += 1
    return steps


def solve_easy():
    samples = easy_in(2)
    print(samples.split())

    for sample_raw in samples.split():
        program, expected = sample_raw.split(",")
        expected = int(expected)

        field = cycle("oygbvr")

        distance = 0
        for i in program:
            distance += walk(field, i)

        print(program, "is", distance, "vs", expected)
        assert distance == expected


def compute_reach(field, of):
    while next(field) != of:
        pass
    return {next(field): 1 + i for i in range(6)}


def max_distance(program):
    colors = "roygbv"
    cnt = Counter(program)
    distance = 0

    remaining = dict()
    for k, size in cnt.items():
        if size > 1:
            distance += (size - 1) * len(colors)
            size = 1
        remaining[k] = size

    field = cycle(colors)
    pos = "r"
    reach = compute_reach(field, pos)
    # print(program, "->", remaining, "starting from", pos)

    while remaining:
        options = [(k, reach[k]) for k in remaining]
        options.sort(key=itemgetter(1))
        # print("for", pos, "we have", options)

        # move
        pos, _ = options[-1]
        steps = remaining.pop(pos)
        if steps > 1:
            remaining[pos] = steps - 1

        distance += reach[pos]
        # print("choosing", pos, "we moved", reach[pos])

        reach = compute_reach(field, pos)

    print(f"Program {program[:13]}... reached {distance:,} steps away.")

    return distance


def solve_normal():

    programs = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ]
    for program, expected in programs:
        distance = max_distance(program)
        assert distance == expected, f"{distance} is not {expected}"
        print(f"{program=} passed")

    program, expected = normal_in(2), 6_241
    distance = max_distance(program)
    assert distance == expected, f"{distance} is not {expected}"
    print(f"{program[:13]=} passed")


if __name__ == "__main__":
    print("easy mode")
    solve_easy()

    print("normal mode")
    solve_normal()
