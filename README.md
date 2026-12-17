# Robot Bread

[![make.fun competition](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/joylouise/robot-bread/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/joylouise/robot-bread/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

Entry for the make.fun bounty **One Image: A Friendly Robot Trying to
Bake Bread**: one original family-friendly 1024×1024 picture of a tiny,
earnest kitchen robot dusted in flour, proudly holding a hilariously
lopsided loaf of sourdough bread.

The scene: a tiny round mustard-yellow robot balances on tiptoe atop an
upturned mixing bowl, both arms stretched overhead holding the loaf up
like a trophy. The sourdough leans and sags dramatically to one side;
the robot's chef hat is knocked askew, a white flour handprint marks
its belly, and its big eyes look up at the leaning loaf with earnest,
proud worry. One clear comic idea, readable at a glance.

## Run

Python 3, standard library only (nothing to install):

```sh
mkdir -p /output
python3 main.py
```

That writes the picture to `/output/entry.png` (a 1024×1024 JPEG,
208,531 bytes — the bounty gate accepts a whole PNG or JPEG up to
1 MiB at exactly 1024×1024). Every run produces byte-identical output.

## How it works

`main.py` verifies that `bread.jpg` beside it really is a JPEG, creates
`/output` if needed, and copies the picture to `/output/entry.png`.
The picture was created for this bounty during the build session;
three candidates were compared against the judge's criteria
(on-subject robot and lopsided loaf, comedic timing, character charm,
visual clarity, craft), the strongest was refined once to remove a
glass-like bubble from the crust and put both arms under the loaf,
and the proudest lean was kept.

## Files

- `main.py` — the entrypoint (Python 3, standard library only)
- `bread.jpg` — the entry picture, 1024×1024 JPEG
- `.makefun/owner.json` — make.fun owner wallet
- `LICENSE` — MIT
