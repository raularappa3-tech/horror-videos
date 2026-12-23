# 3D horror kit — "Lights On Till Morning"
The look of "What If You Left a Baby Alone With SCP-682?" (Dec 23, 2026). `look_reference.jpg` shows it. No AI images: every picture is computed here, and only the voice is bought (ElevenLabs).
As supplied, the kit rebuilds the SCP-682 film. For a new video, copy the folder and change only what the story needs.

## Make a new video (target 35-45 min, 30-35 s long, about 15 shots)
1. Script agreed with Yash, voice made (quote the credits first), saved as `vo.wav`, with word timings.
2. `./build.sh`
3. Add new creatures/props, then scenes, then the shot list.
4. `./quick.sh look.jpg 1.3 12 25` = small finished stills in seconds. **Send Yash 3 stills and wait for his OK before the full render.**
5. `./full.sh` = key pictures, frames, sound, captions, `out.mp4`. Finished key pictures in `k/` are skipped; delete the ones that changed.
6. Cover, then he sees the video before it is posted.

## Files
| File | What to change there |
|---|---|
| `core.h` | maths, smooth blending, noise, cracks. Leave alone |
| `mon.h` | SCP-682: head, teeth, claws, body. Sliders: jaw, spike, armor, stone, soft, claw, pupil, eye, curl, spread |
| `props.h` | baby (laugh, cry, sleep, look), crib, `rowD` = rows of people (kind 1 = doctor, others = armed guards) |
| `scenes.h` | one line per scene: who is where, camera (`look`), lamp (`keyP/keyT/keyI/keySpot`), red back light (`rimD`), room (`env` bits, `wallZ`) |
| `main.c` | renderer, skin/metal/cloth materials. Outputs 5 layers: k lamp, r back light, f fill, e glow, m depth+mask |
| `shots.py` | shot list on the voice clock: start, end, scene, key poses. In-between frames come from optical flow, so 5-9 keys per moving shot, 2 for a still one |
| `edit.py` | per-shot light strength, zoom, shake, sparks, fire, smoke, signs. `base()` holds the standard grade |
| `film.py`, `comp.c` | effects library and fast light mixing |
| `sound.py` | effects made in code + `sfx/`, placed by time; music box; voice levelling |
| `capt.py` | captions: `*red*`, `_yellow_`, `|` = next screen |
| `cover_scene.py` | cover from a full 3D render (1080x1920 layers `cv_*.ppm`, second red pass `cvb_r.ppm`) |
| `cover_frame.py` | cover from any video frame: `cover(grab(path,t), out, 'NOT|MOM', z=..., glow=...)` |

## The look
- Lamp cool white (BGR 1.02,.98,.92), strength 1.05, one hard overhead spot. Fill .30. Exposure 1.45, contrast curve, vignette .75, bloom .35, saturation 1.05.
- Deep red back light (BGR .10,.05,1.0) at 1.05-1.5 on every monster edge. Eyes are the brightest thing in the frame.
- Rusty steel-panel room, black ceiling, floating dust, slow push-in of 2-10% on every shot.
- Baby skin and pale cloth: keep the lamp near .66 or they burn out.
- Cut every 1.2-2.5 s. First shot moves within .4 s.

## Sound
Voice + effects only. No drone, no screech, no hiss. Scare = one deep hit, then silence. Final loudness -15 LUFS.

## Captions and cover
- Poppins Bold 84-124 px, centre at y 1500, 2-4 words at a time, black outline, quick pop.
- Cover: Anton, 2-3 words not in the title, first white and last coloured, slight tilt, baseline y 408, nothing important above y 180 (the channel page crops it). Huge face, no blood. JPG under 2 MB.

## Story rules
Idea hooks by itself. Action in the first 2 s, no recap. Every line makes sense alone. Question/like line only where it fits the story. Last line runs back into the first. Mark "not made for kids".

## Time spent last time (72 s film, 38 shots, 168 key pictures)
Building 25 min, key pictures 36 min, film + sound + fixes 25 min. Shorter film, reused cast and approved stills cut this to about half.
