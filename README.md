# Open Exercise Animations

60 looping 3D strength exercises, as video and as 3D files you can turn. Free, no watermark, no account, no attribution needed.

**[Browse the gallery](https://alejacre.github.io/open-exercise-animations/)** · [catalog.json](catalog.json) · [All files](media)

Each exercise comes as:

- `media/<id>.mp4`: 640×360, H.264, 20 fps, loops, no sound
- `media/<id>.gif`: 320×180
- `media/<id>.jpg`: still image
- `3d/<id>.glb`: one full rep in glTF, with the equipment
- `3d/<id>--<mistake>.glb`: a common mistake, for 20 of the exercises

Working muscles are shown in red. [`catalog.json`](catalog.json) lists the name (English and Spanish), equipment, muscles, mistakes and camera of each one.

## Use

```html
<video src="media/barbell-back-squat.mp4" poster="media/barbell-back-squat.jpg" autoplay loop muted playsinline></video>
```

Copy the files into your app rather than linking to this repository.

### In 3D

[`viewer.js`](viewer.js) is the viewer of the gallery. It needs `three` and the `3d` folder:

```js
import { createViewer } from './viewer.js'

const viewer = await createViewer(canvas)
await viewer.load(exercise, exercise.model, false, () => true)   // exercise: an entry of catalog.json
viewer.speed = 0.5
```

`3d/body.glb` is the skinned body, shared by every exercise. Its vertex colour holds the muscle map: red is the muscle's index in [`3d/muscles.json`](3d/muscles.json) divided by 255, green how much the point belongs to it, blue the crease shade.

## Exercises

<!-- table -->
<table>
<tr><td align="center" width="33%"><a href="media/barbell-back-squat.mp4"><img src="media/barbell-back-squat.gif" alt="Barbell Back Squat" width="260"></a><br>Barbell Back Squat</td><td align="center" width="33%"><a href="media/barbell-bench-press.mp4"><img src="media/barbell-bench-press.gif" alt="Barbell Bench Press" width="260"></a><br>Barbell Bench Press</td><td align="center" width="33%"><a href="media/barbell-romanian-deadlift.mp4"><img src="media/barbell-romanian-deadlift.gif" alt="Barbell Romanian Deadlift" width="260"></a><br>Barbell Romanian Deadlift</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-overhead-press.mp4"><img src="media/barbell-overhead-press.gif" alt="Barbell Overhead Press" width="260"></a><br>Barbell Overhead Press</td><td align="center" width="33%"><a href="media/barbell-deadlift.mp4"><img src="media/barbell-deadlift.gif" alt="Barbell Deadlift" width="260"></a><br>Barbell Deadlift</td><td align="center" width="33%"><a href="media/barbell-bent-over-row.mp4"><img src="media/barbell-bent-over-row.gif" alt="Barbell Bent-Over Row" width="260"></a><br>Barbell Bent-Over Row</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-good-morning.mp4"><img src="media/barbell-good-morning.gif" alt="Barbell Good Morning" width="260"></a><br>Barbell Good Morning</td><td align="center" width="33%"><a href="media/barbell-hip-thrust.mp4"><img src="media/barbell-hip-thrust.gif" alt="Barbell Hip Thrust" width="260"></a><br>Barbell Hip Thrust</td><td align="center" width="33%"><a href="media/barbell-curl.mp4"><img src="media/barbell-curl.gif" alt="Barbell Curl" width="260"></a><br>Barbell Curl</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-upright-row.mp4"><img src="media/barbell-upright-row.gif" alt="Barbell Upright Row" width="260"></a><br>Barbell Upright Row</td><td align="center" width="33%"><a href="media/barbell-skullcrusher.mp4"><img src="media/barbell-skullcrusher.gif" alt="Barbell Skullcrusher" width="260"></a><br>Barbell Skullcrusher</td><td align="center" width="33%"><a href="media/barbell-overhead-triceps-extension.mp4"><img src="media/barbell-overhead-triceps-extension.gif" alt="Barbell Overhead Triceps Extension" width="260"></a><br>Barbell Overhead Triceps Extension</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-close-grip-bench-press.mp4"><img src="media/barbell-close-grip-bench-press.gif" alt="Close-Grip Bench Press" width="260"></a><br>Close-Grip Bench Press</td><td align="center" width="33%"><a href="media/dumbbell-one-arm-row.mp4"><img src="media/dumbbell-one-arm-row.gif" alt="One-Arm Dumbbell Row" width="260"></a><br>One-Arm Dumbbell Row</td><td align="center" width="33%"><a href="media/dumbbell-forward-lunge.mp4"><img src="media/dumbbell-forward-lunge.gif" alt="Dumbbell Forward Lunge" width="260"></a><br>Dumbbell Forward Lunge</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-bench-press.mp4"><img src="media/dumbbell-bench-press.gif" alt="Dumbbell Bench Press" width="260"></a><br>Dumbbell Bench Press</td><td align="center" width="33%"><a href="media/dumbbell-fly.mp4"><img src="media/dumbbell-fly.gif" alt="Dumbbell Fly" width="260"></a><br>Dumbbell Fly</td><td align="center" width="33%"><a href="media/dumbbell-incline-press.mp4"><img src="media/dumbbell-incline-press.gif" alt="Dumbbell Incline Press" width="260"></a><br>Dumbbell Incline Press</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-shoulder-press.mp4"><img src="media/dumbbell-shoulder-press.gif" alt="Dumbbell Shoulder Press" width="260"></a><br>Dumbbell Shoulder Press</td><td align="center" width="33%"><a href="media/dumbbell-lateral-raise.mp4"><img src="media/dumbbell-lateral-raise.gif" alt="Dumbbell Lateral Raise" width="260"></a><br>Dumbbell Lateral Raise</td><td align="center" width="33%"><a href="media/dumbbell-front-raise.mp4"><img src="media/dumbbell-front-raise.gif" alt="Dumbbell Front Raise" width="260"></a><br>Dumbbell Front Raise</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-rear-delt-fly.mp4"><img src="media/dumbbell-rear-delt-fly.gif" alt="Dumbbell Rear Delt Fly" width="260"></a><br>Dumbbell Rear Delt Fly</td><td align="center" width="33%"><a href="media/dumbbell-curl.mp4"><img src="media/dumbbell-curl.gif" alt="Dumbbell Curl" width="260"></a><br>Dumbbell Curl</td><td align="center" width="33%"><a href="media/dumbbell-hammer-curl.mp4"><img src="media/dumbbell-hammer-curl.gif" alt="Dumbbell Hammer Curl" width="260"></a><br>Dumbbell Hammer Curl</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-goblet-squat.mp4"><img src="media/dumbbell-goblet-squat.gif" alt="Dumbbell Goblet Squat" width="260"></a><br>Dumbbell Goblet Squat</td><td align="center" width="33%"><a href="media/dumbbell-sumo-squat.mp4"><img src="media/dumbbell-sumo-squat.gif" alt="Dumbbell Sumo Squat" width="260"></a><br>Dumbbell Sumo Squat</td><td align="center" width="33%"><a href="media/dumbbell-romanian-deadlift.mp4"><img src="media/dumbbell-romanian-deadlift.gif" alt="Dumbbell Romanian Deadlift" width="260"></a><br>Dumbbell Romanian Deadlift</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-bent-over-row.mp4"><img src="media/dumbbell-bent-over-row.gif" alt="Dumbbell Bent-Over Row" width="260"></a><br>Dumbbell Bent-Over Row</td><td align="center" width="33%"><a href="media/dumbbell-shrug.mp4"><img src="media/dumbbell-shrug.gif" alt="Dumbbell Shrug" width="260"></a><br>Dumbbell Shrug</td><td align="center" width="33%"><a href="media/dumbbell-calf-raise.mp4"><img src="media/dumbbell-calf-raise.gif" alt="Dumbbell Calf Raise" width="260"></a><br>Dumbbell Calf Raise</td></tr>
<tr><td align="center" width="33%"><a href="media/dumbbell-reverse-lunge.mp4"><img src="media/dumbbell-reverse-lunge.gif" alt="Dumbbell Reverse Lunge" width="260"></a><br>Dumbbell Reverse Lunge</td><td align="center" width="33%"><a href="media/dumbbell-bulgarian-split-squat.mp4"><img src="media/dumbbell-bulgarian-split-squat.gif" alt="Bulgarian Split Squat" width="260"></a><br>Bulgarian Split Squat</td><td align="center" width="33%"><a href="media/front-plank.mp4"><img src="media/front-plank.gif" alt="Front Plank" width="260"></a><br>Front Plank</td></tr>
<tr><td align="center" width="33%"><a href="media/pull-up.mp4"><img src="media/pull-up.gif" alt="Pull-Up" width="260"></a><br>Pull-Up</td><td align="center" width="33%"><a href="media/chin-up.mp4"><img src="media/chin-up.gif" alt="Chin-Up" width="260"></a><br>Chin-Up</td><td align="center" width="33%"><a href="media/hanging-knee-raise.mp4"><img src="media/hanging-knee-raise.gif" alt="Hanging Knee Raise" width="260"></a><br>Hanging Knee Raise</td></tr>
<tr><td align="center" width="33%"><a href="media/bodyweight-squat.mp4"><img src="media/bodyweight-squat.gif" alt="Bodyweight Squat" width="260"></a><br>Bodyweight Squat</td><td align="center" width="33%"><a href="media/push-up.mp4"><img src="media/push-up.gif" alt="Push-Up" width="260"></a><br>Push-Up</td><td align="center" width="33%"><a href="media/mountain-climber.mp4"><img src="media/mountain-climber.gif" alt="Mountain Climber" width="260"></a><br>Mountain Climber</td></tr>
<tr><td align="center" width="33%"><a href="media/superman.mp4"><img src="media/superman.gif" alt="Superman" width="260"></a><br>Superman</td><td align="center" width="33%"><a href="media/reach-crunch.mp4"><img src="media/reach-crunch.gif" alt="Reach Crunch" width="260"></a><br>Reach Crunch</td><td align="center" width="33%"><a href="media/lying-leg-raise.mp4"><img src="media/lying-leg-raise.gif" alt="Lying Leg Raise" width="260"></a><br>Lying Leg Raise</td></tr>
<tr><td align="center" width="33%"><a href="media/glute-bridge.mp4"><img src="media/glute-bridge.gif" alt="Glute Bridge" width="260"></a><br>Glute Bridge</td><td align="center" width="33%"><a href="media/bench-dip.mp4"><img src="media/bench-dip.gif" alt="Bench Dip" width="260"></a><br>Bench Dip</td><td align="center" width="33%"><a href="media/wide-grip-pull-up.mp4"><img src="media/wide-grip-pull-up.gif" alt="Wide-Grip Pull-Up" width="260"></a><br>Wide-Grip Pull-Up</td></tr>
<tr><td align="center" width="33%"><a href="media/dead-hang.mp4"><img src="media/dead-hang.gif" alt="Dead Hang" width="260"></a><br>Dead Hang</td><td align="center" width="33%"><a href="media/hanging-leg-raise.mp4"><img src="media/hanging-leg-raise.gif" alt="Hanging Leg Raise" width="260"></a><br>Hanging Leg Raise</td><td align="center" width="33%"><a href="media/diamond-push-up.mp4"><img src="media/diamond-push-up.gif" alt="Diamond Push-Up" width="260"></a><br>Diamond Push-Up</td></tr>
<tr><td align="center" width="33%"><a href="media/wide-push-up.mp4"><img src="media/wide-push-up.gif" alt="Wide Push-Up" width="260"></a><br>Wide Push-Up</td><td align="center" width="33%"><a href="media/barbell-sumo-deadlift.mp4"><img src="media/barbell-sumo-deadlift.gif" alt="Barbell Sumo Deadlift" width="260"></a><br>Barbell Sumo Deadlift</td><td align="center" width="33%"><a href="media/barbell-calf-raise.mp4"><img src="media/barbell-calf-raise.gif" alt="Barbell Calf Raise" width="260"></a><br>Barbell Calf Raise</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-split-squat.mp4"><img src="media/barbell-split-squat.gif" alt="Barbell Split Squat" width="260"></a><br>Barbell Split Squat</td><td align="center" width="33%"><a href="media/dumbbell-split-squat.mp4"><img src="media/dumbbell-split-squat.gif" alt="Dumbbell Split Squat" width="260"></a><br>Dumbbell Split Squat</td><td align="center" width="33%"><a href="media/dumbbell-pullover.mp4"><img src="media/dumbbell-pullover.gif" alt="Dumbbell Pullover" width="260"></a><br>Dumbbell Pullover</td></tr>
<tr><td align="center" width="33%"><a href="media/single-leg-romanian-deadlift.mp4"><img src="media/single-leg-romanian-deadlift.gif" alt="Single-Leg Romanian Deadlift" width="260"></a><br>Single-Leg Romanian Deadlift</td><td align="center" width="33%"><a href="media/wall-sit.mp4"><img src="media/wall-sit.gif" alt="Wall Sit" width="260"></a><br>Wall Sit</td><td align="center" width="33%"><a href="media/bird-dog.mp4"><img src="media/bird-dog.gif" alt="Bird Dog" width="260"></a><br>Bird Dog</td></tr>
<tr><td align="center" width="33%"><a href="media/barbell-incline-bench-press.mp4"><img src="media/barbell-incline-bench-press.gif" alt="Barbell Incline Bench Press" width="260"></a><br>Barbell Incline Bench Press</td><td align="center" width="33%"><a href="media/kettlebell-swing.mp4"><img src="media/kettlebell-swing.gif" alt="Kettlebell Swing" width="260"></a><br>Kettlebell Swing</td><td align="center" width="33%"><a href="media/lateral-lunge.mp4"><img src="media/lateral-lunge.gif" alt="Lateral Lunge" width="260"></a><br>Lateral Lunge</td></tr>
</table>
<!-- /table -->

## Make your own

The animations are code: each exercise in [`src/exercises.py`](src/exercises.py) says where the hips, hands and feet are at each point of the rep, and [`src/rig.py`](src/rig.py) solves the joints. [`src/muscles.py`](src/muscles.py) sculpts about 50 muscles on each side of the body from lines over the skin. You need Python 3.11, [`bpy`](https://pypi.org/project/bpy/) 4.5 and ffmpeg. Rendering is set up for Apple GPUs (`METAL` in `rig.py`); change it for other hardware.

```sh
pip install "bpy==4.5.*" --extra-index-url https://download.blender.org/pypi/
python src/render.py push-up --at 0,1     # two test frames, in build/
python src/render_all.py                    # every frame
python src/meta.py && python src/package.py
python src/export3d_all.py                 # the 3D files
```

## Limits

- No coach or physiotherapist has reviewed the technique. Use these as a visual guide, not as medical or training advice.
- The muscles are sculpted by hand from general anatomy and simplified. They are not a medical model.
- There is one body, a man's.

## Licence

- Animations, images, 3D files and `catalog.json`: [CC0 1.0](LICENSE-MEDIA), public domain. Use them for anything, including commercial apps.
- Code: [MIT](LICENSE). `vendor/` is [three.js](https://threejs.org), [MIT](vendor/LICENSE-three.txt).
- The body in `model/body.glb` comes from [OpenGym3D](https://github.com/AssiamahS/opengym3d) ([MIT](model/LICENSE-opengym3d.txt)), made with [MakeHuman / MPFB](https://static.makehumancommunity.org/) (CC0).
