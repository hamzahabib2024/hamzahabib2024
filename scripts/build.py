"""Redraw every picture except the skyline, which the daily workflow handles."""

import badges
import hero
import projects

if __name__ == "__main__":
    hero.build()
    projects.build()
    badges.build()
