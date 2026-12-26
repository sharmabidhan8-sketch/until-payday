# Until payday

A personal spending app set in a living 3D world. It shows what is left to spend until payday, checks a purchase before you pay, locks spending for a set time and tracks savings goals.

- Your numbers are saved in your own browser. An account is optional and keeps your devices matched; the numbers are encrypted with your password first.
- It installs on a phone or computer and opens without internet.
- Use **Setup → Download a backup** to keep your own copy.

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

## Changing the app

The working files are in `source/`. `python3 css4.py && python3 build4.py` puts them together. The build expects the fonts from the npm packages `@fontsource-variable/geist` and `@fontsource-variable/unbounded`, and `OUT` sets the output folder.

The optional sign-in uses the small server in `source/server/`, which runs as a Cloudflare Worker with a D1 database. `source/api.json` holds its address. Numbers are encrypted on the device before they are sent, and the server never receives the password.
