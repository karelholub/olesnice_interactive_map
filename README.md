# Olešnice Historical Atlas

An interactive historical map of Olešnice v Orlických horách and its surroundings. The atlas has 42 stops with timelines and source links, thirteen paper-cut animations, and Czech, English, German and Polish editions.

## Open or publish

Open `site/index.html` in a browser. The map, stories and videos are bundled in that file and work offline. Following source links requires an internet connection.

For Netlify, point the publish directory at `site` and leave the build command empty to deploy the checked-in atlas. After editing the source, regenerate and commit `site/index.html` alongside the changes.

## Edit and rebuild

- `src/atlas.html` contains the interface and the four original stops.
- `src/places.py` contains the additional stops, coordinates, timelines and sources.
- `src/locales/` contains the interface translations, translated stop content and video subtitles.
- `animations/` contains the editable HyperFrames scenes, their artwork and the rendered media used in the atlas.

Run `python3 build.py` from the repository root. The static build uses the Python standard library and does not fetch network resources.

To edit a scene, install GSAP 3.15.0 from npm and copy `node_modules/gsap/dist/gsap.min.js` into that scene directory. Render with HyperFrames 0.9.102. For example, from the repository root:

```sh
npx hyperframes@0.9.102 render animations/kasna --output animations/kasna/kasna.mp4 --fps 24
```

Update the matching `poster.jpg` if the illustration changes, then run the static build again.

## Map data and sources

The offline basemap in `src/map-data.json` contains data © OpenStreetMap contributors, available under the [Open Database License (ODbL)](https://www.openstreetmap.org/copyright). It is a projected, simplified regional extract. Attribution also appears on the map.

Individual stops link to the original historical sources. The illustrations are stylised reconstructions and the original source scans are linked from the atlas.
