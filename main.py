#!/usr/bin/env python3
"""Entry point for the Corgi Astronaut Slurping Ramen in Zero Gravity bounty."""

import os
import sys


def main():
    """Write the deliverable to /output directory."""
    # Create /output directory if it doesn't exist
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Write the ramen description - the deliverable
    deliverable = """# Corgi Astronaut Slurping Ramen in Zero Gravity

A corgi astronaut floats in zero gravity, happily slurping a bowl of floating ramen noodles. The zero-g environment makes the noodles drift gently while the corgi enjoys a weightless dining experience. The ramen bowl itself also floats above the corgi, noodles spinning in lazy spirals around it. A second bowl of noodles hovers nearby, untouched. One noodle trails upward in slow motion behind the corgi.

"""

    output_file = os.path.join(output_dir, "entry.txt")
    with open(output_file, "w") as f:
        f.write(deliverable)

    print(f"Deliverable written to {output_file}")


if __name__ == "__main__":
    main()