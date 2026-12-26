# Until payday

A personal spending app set in a living 3D world. It shows what is left to spend until payday, checks a purchase before you pay, locks spending for a set time and tracks savings goals.

- Your numbers are saved only in your own browser. There is no server and no account.
- It installs on a phone or computer and opens without internet.
- Use **Setup → Download a backup** to move your data to another device.

## Run it on your computer

It is a plain static site, so there is nothing to build:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Putting it online

In the repository, open **Settings → Pages**, choose **Deploy from a branch**, then **main** and **/ (root)**.

When you change any file, also change the version at the top of `sw.js`, or returning visitors keep the old copy.

3D is drawn with [three.js](https://threejs.org) (MIT licence). Fonts are Geist and Unbounded (SIL Open Font Licence).
