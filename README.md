# Class 11–12 Animation

The [explainer skill](.agents/skills/explainer-kurzgesagt-style/SKILL.md) is adapted from Safiullah Rahu’s original `explainer-kurzgesagt-style`. It retains the original sample, visual kit, template and references. The [companion engine](.agents/skills/explainer-engine/SKILL.md) is bundled alongside it. Upstream copyright and third-party notices live in [.agents/skills](.agents/skills/).

The classroom guidance covers cuts, camera moves and the optional axolotl. The axolotl, based on the supplied design, is a separate reusable Python/Cairo rig. Its demo works with Python 3, Pycairo and FFmpeg.

```bash
python3 .agents/skills/explainer-kurzgesagt-style/scripts/demo.py camera-demo.mp4
```

The demo moves through a molecule scene and cuts to a graph. The graph has the whole frame to itself.
