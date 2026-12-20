# Stargazing

A night sky you can stand inside with a **Meta Quest 2** (or drag around in any desktop browser). It runs as a single WebXR page, so there's nothing to install: open the link in the Quest Browser and press **Enter VR**.

**Open it:** https://yuhengf.github.io/Stargazing/page_test.html

![The winter sky over Berkeley with constellation lines and names in English and Chinese](docs/images/sky.jpg)

What it does, in brief:

- **The real sky** for your place and time: 871,000 stars, the Milky Way, the planets, the Sun and the Moon, with names in English and Chinese.
- **Realistic sky light:** moonlight, twilight, daylight and light pollution hide faint stars as they really do, using published models of sky brightness and human vision. Knobs let you turn moonlight and sunlight down.
- **Your eyes adapt** to the dark over a few minutes, the way they do outdoors, so fainter stars fade in.
- **Time-lapse:** play the sky between any two dates, from real time up to 100 years a second, and watch the planets wander or the pole drift with precession.
- **A telescope** that zooms in on any part of the sky.
- **A 3D Moon** built from NASA's lunar maps, with its real phase, libration and eclipses.
- **Interstellar travel** through a 3D map of the stars, with an autopilot to any named star or planet.
- **A solar system** of textured 3D planets in their real positions, and an Earth with clouds, city lights and sun glint on the oceans.
- **Sail with Columbus in 1492.** Cross the Atlantic on the *Santa María* by compass, dead reckoning and the stars.
- **Sound:** crickets and wind on land; waves, creaking timber and canvas at sea.

All the screenshots below come from the desktop view of the page. In the headset the same scenes surround you in 360°.

---

## Contents

1. [Getting started](#getting-started)
2. [The night sky](#the-night-sky)
3. [Telescope and zoom](#telescope-and-zoom)
4. [The Moon and eclipses](#the-moon-and-eclipses)
5. [Interstellar travel](#interstellar-travel)
6. [The solar system](#the-solar-system)
7. [Sailing with Columbus, 1492](#sailing-with-columbus-1492)
8. [Sky light and the faintest stars](#sky-light-and-the-faintest-stars)
9. [Time-lapse](#time-lapse)
10. [Sound](#sound)
11. [VR settings](#vr-settings)
12. [Controls](#controls)
13. [Files in this repo](#files-in-this-repo)
14. [How it works](#how-it-works)
15. [Data and credits](#data-and-credits)

---

## Getting started

**On the Quest 2**

1. Put on the headset and open the **Quest Browser**.
2. Go to `https://yuhengf.github.io/Stargazing/page_test.html`. The first visit downloads about 20 MB of star data. Later visits load from the browser's cache.
3. Press **Enter VR**. Look around, or lie back and look straight up.
4. Press **A** for a help panel that lists the buttons for the mode you're in.

**On a computer**

Open the same link in Chrome, Edge or Firefox. Drag to look around, scroll to zoom, and use the buttons along the bottom (or the keyboard shortcuts in [Controls](#controls)).

![The page on a computer, with the control bar along the bottom](docs/images/desktop.jpg)

The bottom bar controls lines, ground, air glow, night eyes, sound, time (−1 h, now, +1 h, and faster speeds), travel, sailing, zoom to the Moon, the next eclipse, brightness, the time-lapse, sky light, your place, and the VR settings.

---

## The night sky

- **Stars:** 15,500 stars down to magnitude 7 by eye, and 871,000 down to magnitude 11 when you zoom in. Each is drawn with its true colour and brightness. Bright stars twinkle slightly.
- **Milky Way:** a soft glowing band across the sky.
- **Sun, Moon and planets:** placed where they really are for the chosen date, time and place, computed with Astronomy Engine.
- **Celestial pole:** with the lines on, an orange cross marks the point the sky turns around. Today Polaris sits beside it; in a time-lapse over thousands of years you can watch the pole leave Polaris behind.
- **Constellations:** lines and names for all 88. Every name is in **English and Chinese** (for example 猎户座 Orion, 天狼 Sirius).
- **Look-at labels:** whatever you look at gets a label with its name, Bayer designation and magnitude. Labels fade out when you look away, so the sky stays uncluttered.
- **Ground and air glow:** a tree-lined horizon and a faint glow low in the sky. Turn either off to see the full sphere, below your feet too.
- **Night eyes:** as on a real night out, the sky starts muted and fainter stars appear as your eyes adapt: a quick first phase, then a slow one, reaching full adaptation in about 15 minutes. Like real averted vision, the faintest stars show up best a little away from where you look directly. Turn this off to see everything at once.
- **Time:** step an hour at a time, jump back to now, or run faster at 1 min/s, 10 min/s or 1 h/s to watch the sky turn. For longer spans, use the [time-lapse](#time-lapse).
- **Place:** defaults to Berkeley. Type any latitude and longitude, or press **Use my location**.

---

## Telescope and zoom

Zoom into any part of the sky. On a computer, scroll. In VR, press **X** to bring up a telescope on whatever you're looking at; the left stick aims it and the right stick zooms. As you zoom in, fainter stars appear that are too dim to see at normal size.

![The Pleiades through the telescope, with Alcyone labelled](docs/images/telescope.jpg)

---

## The Moon and eclipses

The Moon is a lit 3D sphere textured with NASA's **CGI Moon Kit**: colour from the Lunar Reconnaissance Orbiter's camera and relief from its laser altimeter. The phase, the tilt of the terminator and the libration (the slow wobble that shows slightly different edges of the Moon) are all correct for the moment you're viewing. Craters and seas are labelled in English and Chinese.

Press **Zoom to Moon** (key **M**) to fly in. On a computer the page loads an 8K map; the headset uses the 4K map to save graphics memory.

![The first-quarter Moon with craters and seas labelled](docs/images/moon.jpg)

**Next eclipse** jumps to the next lunar eclipse that is visible from your place, or the next solar eclipse seen from there if that comes first. During a lunar eclipse the Moon turns copper-red as it passes through Earth's shadow. In a solar eclipse the Moon covers the right share of the Sun's disk and the corona appears at totality.

![The total lunar eclipse of 3 March 2026 seen from Berkeley](docs/images/eclipse.jpg)

---

## Interstellar travel

Press **Travel** (key **T**, or hold **A** in VR) and you lift off from 1.5 km above where you're standing. From there you fly through a true 3D map of the stars, built from the AT-HYG catalogue with distances from the Gaia space telescope.

- **Fly anywhere:** in VR, point the right controller and pull the trigger. Speed scales with distance, so a short hop to the Moon and a hundred-light-year jump both take seconds.
- **Autopilot:** look at a star or planet and press **X** (key **G**). The autopilot flies you there and slows down to arrive.
- **Approach a star and it grows smoothly:** first a brighter point, then a glow, then a disc with its true colour.
- **Warp effect:** streaks of starlight at high speed (toggle with the right-stick click or **V**).
- **Big stars:** enlarges every star so you can see the 3D shape of constellations from the side.
- **Home:** press **Y** (key **H**) to fly back and land where you started.

<p>
<img src="docs/images/warp.jpg" width="49%" alt="Warp streaks on the way to Sirius">
<img src="docs/images/sirius.jpg" width="49%" alt="Arriving at Sirius, a white star 8.6 light-years away">
</p>

*Left: warping toward Sirius. Right: arriving at Sirius, 8.6 light-years from the Sun.*

From a distant star the familiar constellations come apart, because their stars lie at very different distances. Press **Grip** (key **L**) to draw the constellation lines in 3D and watch the shapes break up.

---

## The solar system

All eight planets and the Moon are textured 3D bodies that orbit and spin as they really do, with the correct axial tilt. Saturn has its rings. Each planet's label gives its type, its size compared with Earth, and its distance from the Sun.

<p>
<img src="docs/images/jupiter.jpg" width="49%" alt="Jupiter">
<img src="docs/images/saturn.jpg" width="49%" alt="Saturn and its rings">
</p>

Earth gets extra detail:

- an **8K day map**
- **city lights** on the night side
- a separate **cloud layer**
- **sun glint** on the oceans
- a blue **atmosphere** at the edge

![Earth from space: day side with sun glint, clouds, and city lights on the night side](docs/images/earth.jpg)

---

## Sailing with Columbus, 1492

Press **Sail 1492** (key **Y**, or hold **B** in VR) to stand on the deck of the *Santa María* at dusk on 8 September 1492. The fleet has just left the Canary Islands, El Hierro is falling astern, and there are about five weeks of open ocean ahead. Your job is to reach the New World the way Columbus did: by **compass, dead reckoning and the stars**.

<p>
<img src="docs/images/sail_sunset.jpg" width="49%" alt="Sunset ahead of the bow with the binnacle compass">
<img src="docs/images/sail_night.jpg" width="49%" alt="Night at sea under the sails, looking toward the Little Dipper">
</p>

*Left: the first sunset at sea, steering west. Right: night under sail, with Kochab in the Little Dipper.*

**The ship and the sea**

- A hand-built nao with a mainsail, topsail, foresail and mizzen. The sails fill when the wind is behind you and flap when you point too close to it.
- The *Pinta* and *Niña* sail alongside.
- A rolling ocean with an Atlantic swell, sun and moon glint, and foam.
- Choose how much the deck moves under **Motion**: steady, gentle or full.

**Navigating like 1492**

- **Steering:** a square-rigger can't sail closer than about 60° to the wind.
- **Wind and currents:** trade winds blow from the east and northeast and fade north of about 30°N. The Canary, North Equatorial and Antilles currents set you off course.
- **Compass:** the binnacle compass card shows **magnetic** north. It includes the 1492 compass variation, which Columbus noticed changing mid-ocean.
- **Chart (X / C):** your position by dead reckoning (red dashes: compass course and estimated speed, plotted every half-hour glass). You can turn on the true track (blue) to see how far your reckoning has drifted.
- **Quadrant (hold right trigger / Q):** measure Polaris above the horizon to find your latitude. As in 1492, nothing gives you longitude.
- **Compass rose (Y / R):** an optional ring of compass points on the horizon. It's off by default, so you navigate the old way.
- **Log entries:** on the days they happened, short paraphrased notes from Columbus's log appear, such as the first weed of the Sargasso Sea and the false sighting of land on 25 September. Turn them off with **1492 log & hints** (key **H**).
- **Signs of land:** birds stream toward land at dusk and clouds pile up over islands.
- **Landfall:** comes when you're within about 4 nautical miles of a real coastline. The page tells you how many days you were at sea and how far your dead reckoning was off. The clock slows to 60× so the coast doesn't rush past. Keep going and the ship stops at the shore; steer back out to sea to sail on. The continents count too, though only islands are drawn in 3D. The islands are built from Natural Earth coastlines, with heights, and drop below the horizon with Earth's curvature.
- **Time:** run the ship's clock at 1×, 60×, 600× or 3600×, or skip to the next dusk or dawn. Your voyage is saved, so you can leave and pick up where you left off.

<p>
<img src="docs/images/sail_rose.jpg" width="49%" alt="Dusk with the optional compass rose on the horizon and a consort ship">
<img src="docs/images/sail_land.jpg" width="49%" alt="Tenerife on the horizon">
</p>

*Left: the optional compass rose on the horizon at dusk, with one of the consorts. Right: Tenerife rising from the sea.*

![The chart: dead reckoning versus the true track, two days out from the Canaries](docs/images/sail_chart.jpg)

---

## Sky light and the faintest stars

The page works out how bright the sky is in every direction, and from that which stars your eyes can pick out. It updates continuously as the Sun and Moon move:

- **Moonlight** brightens the whole sky, most of all near the Moon. Under a full Moon only stars down to about magnitude 4 show, and the Milky Way disappears.
- **Twilight and daylight:** stars come out one by one after sunset. Venus can just be seen in a clear daytime sky.
- **Eclipses:** during a total lunar eclipse the sky goes dark again, and at a total solar eclipse the brightest stars and planets appear.
- **Light pollution:** choose from a pristine sky down to a city centre. The sky takes on an orange glow, strongest near the horizon.
- **The air itself:** stars low in the sky are dimmed (extinction), so few stars show within a few degrees of the horizon.
- **Your eyes:** fully dark-adapted eyes see about 2.5 magnitudes fainter than eyes fresh from a lit room. The very faintest stars vanish when you look straight at them and come back when you look slightly away, as with real averted vision.

**Brightness and the magnitude scale.** The brightness slider is your eyesight, from 20/40 to 20/10 (the Snellen-ratio term in Schaefer's program). The small numbers above it show which magnitude would be the faintest you could see overhead at each position, and they move as the sky changes. One step on the scale is one magnitude. The centre notch is typical eyes, and the text beside the slider gives the faintest magnitude now and what is limiting it (moonlight, twilight, light pollution, or eyes still adapting). In VR the same scale appears on the panel whenever you change brightness with the right stick.

**Sky light knobs.** Open **Sky light** in the bottom bar:

| Knob | What it does |
|---|---|
| Moonlight hides faint stars | 100% is realistic; 0% shows the sky as if the Moon gave no light |
| Twilight and daylight hide faint stars | 100% is realistic; 0% lets you see stars in twilight and even by day |
| Light pollution | None (21.7 mag/arcsec²), rural (Bortle 3), suburban (Bortle 5), bright suburb (Bortle 7) or city centre (Bortle 9) |

In VR, hold **Y** (key **K** on a computer) to cycle between realistic, no moonlight, and no moon or sun light. **At sea with Columbus the sky is always realistic**, with no light pollution.

**Where the numbers come from:**

- **Sky brightness and the faintest star:** Brad Schaefer's program VISLIMIT.BAS, from "To the Visual Limits", *Sky & Telescope*, May 1998, p. 57 ([listing on S&T's BASIC programs page](https://skyandtelescope.org/astronomy-resources/basic-programs-from-sky-telescope/)). It adds up natural airglow, twilight, daylight and moonlight, with the atmosphere's extinction, then turns the sky brightness into the faintest visible star with Hecht's threshold law. The page uses the program's own V-band constants: rods below 1,500 nanolamberts and cones above, as in the program, with rods used only once your eyes are dark-adapted.
- **Moonlight:** the program's moonlight term is the model of [Krisciunas & Schaefer 1991](https://doi.org/10.1086/132921), which agreed with measured sky brightness to within about 8–23%.
- **The threshold law:** [Schaefer 1990](https://doi.org/10.1086/132629) describes it and tests it against 314 observed limiting magnitudes. For a typical observer under a typical sky it predicts magnitude 6.05 overhead, matching the usual rule that the naked eye reaches about 6th magnitude.
- **Units:** [Garstang 1989](https://doi.org/10.1086/132436) converts between sky brightness in nanolamberts and magnitudes per square arcsecond.

The extinction coefficient is 0.20 magnitudes per air mass on land (a good clear night) and 0.25 at sea.

---

## Time-lapse

Open **Time-lapse** in the bottom bar to play the sky between two dates, looping, at any speed from real time up to **100 years per second**.

- **From and To:** any dates between the year 1 and 9999. Or press a preset:
  - **Tonight:** sunset to sunrise at your place, at 10 min/s
  - **This year:** a year at 1 week/s
  - **100 years:** a century at 1 year/s, with the stars held still
  - **Pole drift to 9999:** 8,000 years at 100 years/s
- **Speed:** a slider from real time to 100 years/s, marked at 1 min, 1 h, 1 day, 1 month, 1 year, 10 years and 100 years per second.
- **Sky motion:** at high speed the daily turning of the sky becomes a blur, so you can choose what the sky does:
  - **True clock:** the sky turns as it really does (best up to a few hours per second)
  - **Same clock time each night:** you see the sky at the same time every night, so the seasons' constellations drift past
  - **Stars held still:** the stars stay put and you watch the Sun, Moon and planets move against them, Mars looping backwards and Jupiter meeting Saturn
  - **Auto** (the default) picks true clock up to 6 h/s, same clock time up to 2 years/s, and stars held still above that
- **Dark sky while fast-forwarding** (on by default) stops the Sun and Moon lighting the sky above 6 h/s. Even with it off, the page never lets them flash the sky more than twice a second. Any body that would jump more than about 12° between frames is hidden.
- **Position:** drag to scrub through the window. Loop and Play backwards do what they say.

Over thousands of years the pole moves with precession: Polaris is the pole star now, the pole passes through Cepheus around the year 6000, and it heads towards Deneb by 9999. The stars' own motions through space are not modelled, so constellation shapes stay fixed.

In VR, set the window up on the page first. Then **B** plays and pauses, and the right stick ↔ changes the speed. On a computer, **P** plays and pauses, and **,** and **.** halve and double the speed.

---

## Sound

Press **Sound** (key **S**, or the left trigger in VR). Sound comes from all around you.

- **On land:** crickets placed around you in the grass, and a breeze.
- **At sea:**
  - waves slap the hull in time with the swell, with foam and the bow wave
  - wind in the rigging rises with wind speed
  - sails flap when you point too close to the wind
  - timbers creak as the ship rolls
  - surf grows louder as you near an island, with seabirds
- **In space:** a low drone and a rush of motion that rises with speed.

The page streams real recordings of crickets, wind and surf from Wikimedia Commons (see credits). If those can't load, it switches to synthesized sounds. Sound turns on automatically when you board the ship.

---

## VR settings

Open **VR settings** before entering VR:

| Setting | Options | Notes |
|---|---|---|
| Render scale | 1.0 (Quest default) · native · 1.5 · 1.75 · 2.0 | Higher is sharper but takes more GPU time |
| Refresh rate | 72 · 90 · 120 Hz | Higher is smoother; drop it if you see stutter |
| Foveation | off · low · medium · high | Lowers resolution at the edges to save power |
| Stars | 871,000 · 330,000 · 126,000 | Use fewer if travel stutters |

In VR, press **A** to show what the headset actually granted (resolution, refresh rate, foveation, frame drops).

---

## Controls

### Quest 2 controllers


| | Night sky | Travel | Sailing |
|---|---|---|---|
| **Left stick** | Turn the view · click: level it · hold: night eyes | Turn the view · click: level | Turn the view · click: level |
| **Right stick ↔** | Step time · during a time-lapse: its speed | Cruise speed | Steer port / starboard |
| **Right stick ↕** | Brightness | Brightness | Brightness |
| **Right-stick click** | | Warp effect | Skip to dusk / dawn |
| **Right trigger** | Constellation lines | Fly where you point | Hold: quadrant (Polaris) |
| **Left trigger** | Sound | Fly backwards | Sound |
| **Grip** | Ground | 3D constellation lines | Constellation lines |
| **A** | Panel and help · **hold: travel** | Hold: leave travel | |
| **B** | Time speed (time-lapse: play/pause) · **hold: sail** | Big stars | Clock speed · hold: leave the ship |
| **X** | Telescope on what you look at | Autopilot to what you look at | Chart |
| **Y** | Air glow · hold: sky light presets | Home | Compass rose → true position → off |

### Keyboard and mouse

Drag to look and scroll to zoom in every mode.

| Night sky | Travel | Sailing |
|---|---|---|
| **L** lines · **G** ground · **A** air glow | **W / S** forward / back | **A / D** steer |
| **N** night eyes · **S** sound | **G** autopilot to target · **H** home | **C** chart · **Q** quadrant |
| **M** zoom to Moon | **B** big stars · **V** warp | **R** compass rose · **P** true position |
| **[ / ]** −1 h / +1 h · **0** now · **F** time speed | **[ / ]** slower / faster cruise | **J** skip to dusk/dawn · **F** clock speed |
| **K** sky light presets | | |
| **P** time-lapse play/pause · **, / .** slower / faster | | |
| **− / +** brightness | **L** 3D lines | **H** hints · **L** lines · **S** sound · **N** night eyes |
| **T** travel · **Y** sail | **T** leave travel | **Y** leave the ship |

---

## Files in this repo

The page loads its data files from the same folder, so keep them next to `page_test.html`.

| File | What it is |
|---|---|
| `page_test.html` | The whole app: code, bright-star catalogue and constellations (about 0.8 MB) |
| `stars_athyg.txt` | 871,000 stars with 3D positions, brightness and colour (AT-HYG), base64 |
| `moon_color_4k.jpg`, `moon_color_8k.jpg`, `moon_normal_4k.jpg` | NASA CGI Moon Kit colour and relief maps |
| `planet_*.jpg`, `saturn_ring.png` | Planet surface maps and Saturn's ring profile |
| `earth_day_8k.txt`, `earth_night_4k.txt`, `earth_clouds_4k.txt` | Earth day, city-light and cloud maps (compressed KTX2 textures, base64) |
| `earth_ocean.png` | Land/ocean mask for sun glint |
| `islands.txt` | 3D meshes of Atlantic and Caribbean islands for the voyage, base64 |
| `stars3d.txt` | An older star file that the page no longer uses |
| `docs/images/` | Screenshots for this README |

The data files are base64 text rather than binary, so any static host can serve them (GitHub Pages included).

---

## How it works

- **WebXR:** the browser's VR interface. On the Quest 2 the page asks for an immersive session and renders both eyes at the headset's refresh rate, with no app install needed.
- **three.js** draws the scene with custom shaders. Stars are points whose size and brightness come from their magnitude. The Moon, planets, sea and ship are lit 3D meshes.
- **Astronomy Engine** computes where the Sun, Moon and planets are, the Moon's phase and libration, and eclipses. All of it runs in the browser.
- **Night eyes** blends the eye's two thresholds over time: cones at first, then rods as they dark-adapt over about 15 minutes. The faintest stars fade when you look straight at them, because the centre of the eye has no rods.
- **Sky light** evaluates the sky-brightness model for each star's direction in the star shader, then hides the star if it is fainter than the eye can see against that patch of sky.
- **Travel** keeps every star in GPU memory and moves you through them. Bright stars near you switch to glow sprites matched to the star's dot, so they grow smoothly as you approach instead of popping.
- **Sailing** runs a small physics model: the wind field, ocean currents, a square-rigger's speed for each wind angle, leeway, and the 1492 compass variation. Waves are Gerstner waves computed on the GPU. Distant islands sink below the horizon with Earth's curvature (using a standard refraction allowance).
- **Sound** uses the Web Audio API. Positional sources move with the scene, and a generated reverb gives the space some depth.

---

## Data and credits

| What | Source | Licence |
|---|---|---|
| Bright stars and constellations | Hipparcos / Tycho via [d3-celestial](https://github.com/ofrohn/d3-celestial) | BSD 3-Clause |
| Faint stars and 3D star map | [AT-HYG v3.2](https://github.com/astronexus/athyg-database) (David Nash), distances from Gaia DR3 | CC BY-SA 4.0 |
| Positions of Sun, Moon and planets; eclipses | [Astronomy Engine](https://github.com/cosinekitty/astronomy) (Don Cross) | MIT |
| 3D rendering | [three.js](https://threejs.org) | MIT |
| Moon maps | [NASA SVS CGI Moon Kit](https://svs.gsfc.nasa.gov/4720) (LRO LROC colour, LOLA elevation) | NASA, public domain |
| Planet maps, Earth day, cloud and night maps | [Solar System Scope](https://www.solarsystemscope.com/textures/) (KTX2 versions of the Earth maps from MustafaAljumayli's portfolio project) | CC BY 4.0 |
| Coastlines and islands | [Natural Earth](https://www.naturalearthdata.com) | Public domain |
| 1492 compass variation | after Goldsmith & Richardson (1992) | Published research |
| Sky brightness and faintest visible stars | Schaefer, VISLIMIT.BAS (*Sky & Telescope*, May 1998, p. 57); [Krisciunas & Schaefer 1991](https://doi.org/10.1086/132921); [Schaefer 1990](https://doi.org/10.1086/132629); [Garstang 1989](https://doi.org/10.1086/132436) | Published research |
| Field cricket recording | Thatcher, Wikimedia Commons (`Field_cricket_Gryllus_pennsylvanicus.ogg`) | CC BY-SA 3.0 |
| Field cricket recording | Baudewijn Odé, Wikimedia Commons (`Gryllus_campestris_-_sound.ogg`) | CC BY-SA 4.0 |
| Surf recording | Luftrum, Wikimedia Commons (`Oceanwavescrushing.ogg`) | CC BY 3.0 |
| Wind recording | Tvabutzku1234, Wikimedia Commons (`Howling_wind.ogg`) | CC0 |

Everything else (the ship, ocean, sounds that aren't recordings, and the voyage model) is generated in code by the page itself.
