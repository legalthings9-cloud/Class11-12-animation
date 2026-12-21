# Camera and editing

| Technique | Use it when | Example |
| --- | --- | --- |
| Hard cut | A new idea needs a clean frame | Cut from a molecule collision to a rate graph |
| Match cut | The same shape or motion connects two shots | Align a clock face with a circular pressure gauge |
| Push in | A detail explains a result | Move from a beaker to two reacting particles |
| Pull back | Context explains why a detail matters | Reveal more molecules around a single collision |
| Pan with parallax | Two subjects occupy one space | Follow a product from one lab station to the next |

For a push or pan, define the initial and final camera center and zoom. Transform the world as `screen = screen_center + zoom * (world - camera_center)`. Ease between the endpoints, using `p = u*u*(3-2*u)` for normalized time `u` clamped to zero through one. Use a smaller fraction of the camera translation for distant layers. Keep titles in screen space. Review the swept area for unwanted overlaps and empty gaps.

For a cut, stop drawing the outgoing shot at the edit time and start the incoming shot on the same frame boundary. Align screen position, scale, and direction when the edit is a match cut. Use a brief pause where the narration asks viewers to think. Start with moves around half a second to one second in teaching scenes, then adjust to the material and pacing.

The sample rig is procedural. Time drives the gills, tail, blink, limbs, and body tilt. Set the position, size, and facing direction per shot. Leave the character out of a dense diagram if it competes for attention. The demo deliberately uses the mascot in the opening and gives the graph the screen on its own.
