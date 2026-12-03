# Demo animation

The source is `assets/features/skill-and-ryze.html`. Use `#t=0` to see the first frame and `#t=5` to see the final frame.

From the repository root, render with Playwright and assemble with Python and Pillow:

```sh
node .github/animation/frames.js assets/features/skill-and-ryze.html /path/to/frames 5
python .github/animation/assemble.py /path/to/frames assets/features/skill-and-ryze.gif
```

Create the frames folder first. Use a fresh folder for each run.
