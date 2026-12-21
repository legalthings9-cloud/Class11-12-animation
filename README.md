# Class 11–12 Animation

Reusable production skills and assets for animated classroom explainers.

[Science animation skill](.agents/skills/science-animation/SKILL.md) covers shot planning, cuts, camera transitions, and the optional axolotl. The rig is reusable in Python/Cairo and includes animated gills, tail, eyes, and limbs.

Install Python 3, Pycairo, and FFmpeg. From the repository root, render the demo with:

```bash
python3 .agents/skills/science-animation/scripts/demo.py camera-demo.mp4
```

The demo starts with a camera move through a molecule scene, then cuts to a graph that stands on its own. The axolotl design was provided by the project owner.
