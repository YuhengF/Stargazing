# Stargazing

A night sky you can stand inside with a **Meta Quest 2** (or drag around in any desktop browser). It runs as a single WebXR page, so there's nothing to install: open the link in the Quest Browser and press **Enter VR**.

**Open it:** https://yuhengf.github.io/Stargazing/page_test.html

![The winter sky over Berkeley with constellation lines and names in English and Chinese](docs/images/sky.jpg)

What it does, in brief:

- **The real sky** for your place and time: 871,000 stars, the Milky Way, the planets, the Sun and the Moon, with names in English and Chinese.
- **Realistic sky light:** moonlight, twilight, daylight and light pollution hide faint stars as they really do, using published models of sky brightness and human vision. Knobs let you turn moonlight and sunlight down.
- **Your eyes adapt** to the dark over a few minutes, the way they do outdoors, so fainter stars fade in.
- **A settings menu inside the headset:** time-lapse, sky light, date, place, travel destinations and the headset's own settings (refresh rate, foveation, star count) without taking the headset off.
- **Time-lapse:** play the sky between any two dates, from real time up to 100 years a second, and watch the planets wander or the pole drift with precession.
- **A telescope** that zooms in on any part of the sky.
- **A 3D Moon** built from NASA's lunar maps, with its real phase, libration and eclipses.
- **Interstellar travel** through a 3D map of the stars, out of the Milky Way to see it from above, and on to Andromeda, with an autopilot and a soundscape that changes as you go.
- **A solar system** of textured 3D planets in their real positions, and an Earth with clouds, city lights and sun glint on the oceans.
- **Sail with Columbus in 1492.** Cross the Atlantic on the *Santa María* by compass, dead reckoning and the stars.
- **Sound:** crickets and wind on land; waves, creaking timber and canvas at sea.

All the screenshots below come from the desktop view of the page. In the headset the same scenes surround you in 360°.

---

## Contents

1. [Getting started](#getting-started)
2. [The night sky](#the-night-sky)
3. [Telescope and zoom](#telescope-and-zoom)
   - [Deep-sky objects](#deep-sky-objects)
   - [Live sky events: satellites and meteors](#live-sky-events-satellites-and-meteors)
   - [Guided tours](#guided-tours)
4. [The Moon and eclipses](#the-moon-and-eclipses)
5. [Interstellar travel](#interstellar-travel)
6. [The solar system](#the-solar-system)
7. [Sailing with Columbus, 1492](#sailing-with-columbus-1492)
8. [Sky light and the faintest stars](#sky-light-and-the-faintest-stars)
9. [Time-lapse](#time-lapse)
10. [Sound](#sound)
11. [The settings menu in VR](#the-settings-menu-in-vr)
12. [VR settings](#vr-settings)
13. [Running on a PC](#running-on-a-pc)
14. [Controls](#controls)
15. [Files in this repo](#files-in-this-repo)
16. [How it works](#how-it-works)
17. [Data and credits](#data-and-credits)

---

## Getting started

**On the Quest 2**

1. Put on the headset and open the **Quest Browser**.
2. Go to `https://yuhengf.github.io/Stargazing/page_test.html`. The first visit downloads about 20 MB of star data. Later visits load from the browser's cache.
3. Press **Enter VR**. Look around, or lie back and look straight up.
4. Press **A** for a help panel that lists the buttons for the mode you're in, and hold **A** for the settings menu.

**On a computer**

Open the same link in Chrome, Edge or Firefox. Drag to look around, scroll to zoom, and use the buttons along the bottom (or the keyboard shortcuts in [Controls](#controls)).

![The page on a computer, with the control bar along the bottom](docs/images/desktop.jpg)

The bottom bar controls lines, ground, air glow, night eyes, sound, time (−1 h, now, +1 h, and faster speeds), travel, sailing, zoom to the Moon, the next eclipse, brightness, the time-lapse, sky light, your place, and the VR settings.

---

## The night sky

- **Stars:** 15,500 stars down to magnitude 7 by eye, and 871,000 down to magnitude 11 when you zoom in. Each is drawn with its true colour and brightness. Bright stars twinkle slightly.
- **Milky Way:** a glowing band with its bright star clouds (Sagittarius, Scutum, Cygnus, Carina), dark lanes (the Great Rift, the Coalsack, the Pipe), and a warmer tint towards the centre. It fades with moonlight, twilight and light pollution.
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

### Deep-sky objects

All 110 Messier objects and about 800 of the brighter NGC and IC objects are on the sky: galaxies, star clusters, nebulae, planetary nebulae and supernova remnants, plus the two Magellanic Clouds. Look at one and its label gives its name in English and Chinese, its type, magnitude and, for Messier objects, its distance.

- **What you can see by eye.** Each object glows only as much as the eye could see it: its surface brightness is compared with the sky behind it, and smaller objects need more contrast before they show. Under a dark sky the Andromeda Galaxy, the Orion Nebula, the Magellanic Clouds and a few bright clusters appear as faint smudges; moonlight, twilight or light pollution wash them out. In the telescope they look bigger, so many more come into view.
- **Photos when zoomed.** Zoom in (the telescope in VR, scrolling on a computer) and a survey photo of each object in view fades in, lined up with the stars: Pan-STARRS colour images for small objects in the northern three-quarters of the sky, the Digitized Sky Survey's colour images otherwise. They load from the CDS hips2fits service as you look, a second or two each, so they need an internet connection.
- **Switches:** **Deep sky** on the page (key **O**), and in VR hold **A** → **Sky** → **Deep sky** and **Photos in the telescope**.

The catalogue is [OpenNGC](https://github.com/mattiaverga/OpenNGC) by Mattia Verga (CC BY-SA 4.0); Messier distances are from Fred Espenak's [Messier catalog](https://astropixels.com/messier/messiercat.html); [scripts/pack_dso.py](scripts/pack_dso.py) builds `dso.json` from them.

### Live sky events: satellites and meteors

Open **Events** on the page, or in VR hold **A** and choose the **Events** tab.

- **Satellites.** The ISS, Tiangong, the Hubble Space Telescope and about 150 of the brightest satellites cross the sky where they really are, shining only while sunlight reaches them: watch one fade as it slides into Earth's shadow. Look at one to see its name, brightness and distance. The **Events** list gives the next visible passes of the ISS, Tiangong and Hubble over the coming week (higher than 10°, lit by the Sun, in a sky darker than civil twilight), with the time, the highest point, the brightness and the directions where it appears and disappears. Choose one and the clock jumps to a minute before it appears, running at normal speed.
  Orbits are the current element sets from [CelesTrak](https://celestrak.org), downloaded at most every 12 hours, and positions are worked out with the SGP4 model ([satellite.js](https://github.com/shashwatak/satellite-js)). Brightness is estimated from each satellite's standard magnitude, distance and the angle of the sunlight, so it is a guide rather than a forecast.
- **Meteor showers.** Thirteen annual showers with their radiants, peak dates, rates and speeds from the [IMO meteor shower calendar](https://www.imo.net/resources/calendar/). While one is active, meteors streak away from its radiant at the rate an observer would count: the shower's zenithal hourly rate × the sine of the radiant's altitude, reduced when moonlight, twilight or light pollution hide the fainter ones, plus a few sporadic meteors an hour. Meteors appear only when time runs at normal speed and the Sun is at least 10° below the horizon. Look at a radiant to see the current rate; choose a shower in the list to go to 3 a.m. on its peak night.

### Guided tours

Open **Tours** on the page, or in VR hold **A** and choose the **Tours** tab. Seven tours:

- **Tonight's sky**, made from what is actually up at your place and time: the Moon and its phase, the bright planets, the brightest stars, a couple of deep-sky objects, an active meteor shower and the next station pass. If it is daytime, the clock moves on to 9:30 this evening.
- **Orion and the winter stars**, **The Summer Triangle and the Milky Way's heart**, **Andromeda and the autumn sky**, **Spring: from the Big Dipper to Arcturus and Spica**.
- Two from Chinese astronomy: **牛郎织女 The Cowherd and the Weaver Girl** (Vega, Altair and his children, the River of Heaven, the Heavenly Ford) and **北斗与紫微垣 The Northern Dipper and the Purple Enclosure** (the seven stars' names, the handle that tells the seasons, Alcor as an eyesight test, the emperor's palace around the pole).

For the seasonal tours the clock jumps to a good evening for them, moved within a fortnight to the night with the least moonlight, and you start with eyes used to the dark. Each step has a caption (with Chinese names); where the browser has a voice, it is also read aloud in English (**Narration** switches it off). In VR an arrow at the edge of your view points to the next object, and the tour moves on by itself once the words are done and you have looked at it; **right trigger** goes on at once and **B** stops. On a computer the view turns to each object; **Space** or **N** goes on and **Esc** stops. If an object is below your horizon at the time, the caption says so.

---

## The Moon and eclipses

The Moon is a lit 3D sphere textured with NASA's **CGI Moon Kit**: colour from the Lunar Reconnaissance Orbiter's camera and relief from its laser altimeter. The phase, the tilt of the terminator and the libration (the slow wobble that shows slightly different edges of the Moon) are all correct for the moment you're viewing. Craters and seas are labelled in English and Chinese.

Press **Zoom to Moon** (key **M**) to fly in. On a computer the page loads an 8K map; the headset uses the 4K map to save graphics memory.

![The first-quarter Moon with craters and seas labelled](docs/images/moon.jpg)

**Next eclipse** jumps to the next lunar eclipse that is visible from your place, or the next solar eclipse seen from there if that comes first. During a lunar eclipse the Moon turns copper-red as it passes through Earth's shadow. In a solar eclipse the Moon covers the right share of the Sun's disk and the corona appears at totality.

![The total lunar eclipse of 3 March 2026 seen from Berkeley](docs/images/eclipse.jpg)

---

## Interstellar travel

Press **Travel** (key **T**, or hold **Y** in VR) and you lift off from 1.5 km above where you're standing. From there you fly through a true 3D map of the stars, built from the AT-HYG catalogue with distances from the Gaia space telescope.

- **Fly anywhere:** in VR, point the right controller and pull the trigger. The right stick ↔ sets the cruise speed, from a walk up to about a million light years a second. Speed is capped only by what lies ahead: something you'd hit slows you in full, something you'll pass well clear of slows you a little, and anything behind you not at all. The readout names what is slowing you.
- **Autopilot:** look at a star, planet or galaxy and press **X** (key **G**). The autopilot flies you there and slows down to arrive. A short hop to the Moon and a trip to Andromeda both take seconds.
- **Approach a star and it grows smoothly:** first a brighter point, then a glow, then a disc with its true colour.
- **Warp effect:** streaks of starlight at high speed (toggle with the right-stick click or **V**).
- **Big stars:** enlarges every star so you can see the 3D shape of constellations from the side.
- **Home:** press **Y** (key **H**) to fly back to Earth, seen from space. Press it again there, without moving off, to land where you started and leave travel. Holding **Y** leaves travel at once.

<p>
<img src="docs/images/warp.jpg" width="49%" alt="Warp streaks on the way to Sirius">
<img src="docs/images/sirius.jpg" width="49%" alt="Arriving at Sirius, a white star 8.6 light-years away">
</p>

*Left: warping toward Sirius. Right: arriving at Sirius, 8.6 light-years from the Sun.*

From a distant star the familiar constellations come apart, because their stars lie at very different distances. Press **Grip** (key **L**) to draw the constellation lines in 3D and watch the shapes break up.

**Beyond the star map.** The star catalogue reaches a few thousand light years. Further out, a model of the whole Milky Way takes over: a bar and bulge, four trailing spiral arms with the Sun between the Sagittarius and Perseus arms, blue young stars and pink star-forming regions along the arms, dark dust lanes, and globular clusters in the halo. It is drawn three ways at once, each where it works best:

- **Glowing clouds** give the galaxy its depth and its edge-on look.
- **A sharp disc texture** (17 pc detail, painted once when travel starts) takes over when you see a disc from well outside it, not edge-on: star clouds, bright clusters, pink knots and threads of dust stay crisp instead of blurring into haze. Andromeda gets one too.
- **About 300,000 of the galaxy's brightest giants and supergiants** are real point stars, so flying into the bulge, an arm, a globular cluster or the Magellanic Clouds you see sharp stars around you, not fog. The Large and Small Magellanic Clouds and the Andromeda Galaxy sit at their real distances and directions. Fly to them by looking at them and pressing **X**, or pick **Galactic centre**, **Above the Milky Way**, **Large Magellanic Cloud** or **Andromeda** in the settings menu.

<p>
<img src="docs/images/milky_way_above.jpg" width="44%" alt="The Milky Way seen from 45,000 parsecs above its disc">
<img src="docs/images/galactic_centre.jpg" width="54%" alt="Arriving 900 parsecs from the galactic centre: the bulge and its crowded stars, with the dust lane across it">
</p>

*Left: the Milky Way from above its disc. Right: arriving at the galactic centre, with the bulge's stars and the dust lane in front of it.*

**Sound of the voyage** (it turns on when you start travelling): a soft chord that changes with your distance from the Sun, warm among the planets, open in the outer solar system, sparse between the stars and vast out among the galaxies. A rush of air rises with your speed, and a glassy shimmer joins in above a light year a second. Each planet has its own voice as you pass close: Venus a thick warm drone, Earth a gentle chord, Mars a dusty wind, Jupiter a deep hum with a sweeping radio hiss, Saturn slow bell tones, Uranus and Neptune icy glass and cold wind. A star you fly close to adds a low roar, pitched by its colour.

**Keeping the headset smooth.** The 1.2 million stars (the catalogue plus the galaxy's own) are sorted into about 2,900 small boxes, brightest first inside each box. Every so often each box hands the headset only the stars that could be bright enough to see from where you are, so it draws 20,000 to 160,000 stars instead of all of them, with no visible difference. If the headset still starts dropping frames, it quietly draws fewer faint stars until it keeps up. The settings menu's Headset tab shows frames per second and dropped frames, and lets you lower the refresh rate or raise foveation on the spot.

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

In VR, the same switches are in the settings menu (hold **A**). On a computer, **K** cycles between realistic, no moonlight, and no moon or sun light. **At sea with Columbus the sky is always realistic**, with no light pollution.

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

In VR, open the settings menu (hold **A**) for presets, play, pause and speed; **B** also plays and pauses, and the right stick ↔ changes the speed. On a computer, **P** plays and pauses, and **,** and **.** halve and double the speed.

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
- **In space:** a chord that changes with your distance from the Sun, a rush that rises with speed, a voice for each planet you pass and a roar near stars (see [Interstellar travel](#interstellar-travel)).

The page streams real recordings of crickets, wind and surf from Wikimedia Commons (see credits). If those can't load, it switches to synthesized sounds. Sound turns on automatically when you board the ship.

---

## The settings menu in VR

Hold **A** to open a settings panel in front of you. Point at it with the right controller and pull the trigger to choose; press **B** or **A** to close it. It has four tabs.

<p><img src="docs/images/vr_menu.jpg" width="60%" alt="The settings menu inside the headset"></p>

- **Sky:** the time-lapse (play and pause, slower and faster, stop, the four presets, sky motion, loop and backwards); sky light (moonlight, twilight and daylight, light pollution); and view (set north to where you're facing, night eyes, lines, ground, sound).
- **Place & time:** now, an hour, a day, a month or a year either way, the clock speed, and eight places from Mauna Kea and the Atacama Desert to Sydney, Tromsø and the North Pole.
- **Travel:** fly to the galactic centre, above the Milky Way, either Magellanic Cloud or Andromeda; fly home; leave travel; big stars, warp streaks and lines.
- **Headset:** frames per second and dropped frames; refresh rate (72, 80, 90 or 120 Hz, applied at once); foveation (applied at once); how many catalogue stars to load; and render scale (used the next time you enter VR). On a PC the last row is anti-aliasing instead: the resolution there comes from Link.

**After recentring the headset.** Holding the Oculus button to recentre turns the headset's idea of "forward", which turns the sky with it. If the browser reports by how much, the page turns the sky back automatically. If not, face the real north (or wherever you want north to be) and choose **Set north to where I face**. The Quest has no compass the page can read, so it can't find true north by itself.

---

## VR settings

Open **VR settings** before entering VR:

| Setting | Options | Notes |
|---|---|---|
| Render scale (Quest) | 1.0 (Quest default) · native · 1.5 · 1.75 · 2.0 | Higher is sharper but takes more GPU time. On a PC the size comes from Link: see [Sharper picture on a PC](#sharper-picture-on-a-pc) |
| Anti-aliasing (PC) | Off (default) · On | Smoother lines and horizon, but several hundred MB more graphics memory at Link's top resolution |
| Refresh rate | 72 · 90 · 120 Hz | Higher is smoother; drop it if you see stutter |
| Foveation | off · low · medium · high | Lowers resolution at the edges to save power |
| Detail level | Quest · PC | PC loads up to 10 million real stars from Gaia DR3, a sharper galaxy and 3× the galaxy's stars (see [Running on a PC](#running-on-a-pc)) |
| Stars | 10 million or 5.4 million (Gaia, PC only) · 871,000 · 330,000 · 126,000 | Use fewer if travel stutters |

In VR, all of these are in the settings menu's **Headset** tab (hold **A**), with what the headset actually granted (resolution, refresh rate, foveation, frame drops).

---

## Running on a PC

The same page can run on a Windows PC with the Quest connected by Link. The PC's graphics card draws everything and the headset only shows the picture, so there is far more power for stars.

**What you need:** a Windows 10 or 11 PC (Link does not run on a Mac), a graphics card Meta supports for Link (it recommends an Nvidia RTX 20 series or AMD Radeon RX 6000 series or newer), and a good USB-C cable or Air Link over strong Wi-Fi. The cable keeps the tiniest stars sharpest.

1. Install the **Meta Horizon Link** app on the PC, sign in and pair the Quest.
2. In the app, go to **Settings > General** and next to **OpenXR Runtime** choose **Set Meta Horizon Link as active**. Chrome talks to headsets through OpenXR.
3. Plug in the cable and turn on Link from the headset's Quick Settings.
4. On the PC, open **Microsoft Edge** (see below about Chrome), go to the page, open **VR settings**, set **Detail level** to **PC**, wait for the Gaia stars to load, and press **Enter VR**.

**Use Edge rather than Chrome.** On a laptop with an RTX 3070, Windows 11 and Meta Horizon Link, Chrome 159 refused every VR session over Link with "The specified session configuration is not supported", even the official WebXR sample, with every switch below set and Link's settings correct. Edge, which is built on the same engine, entered VR straight away with the shortcut:

`"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --user-data-dir=C:\EdgeVR --force-webxr-runtime=openxr --no-sandbox https://yuhengf.github.io/Stargazing/page_test.html`

Try it without `--no-sandbox` too: if VR still starts (perhaps after a delay of up to a minute), leave that switch off, since it turns off the browser's main security protection.

On PC browsers the page also works around a problem with three.js, the 3D library it uses: over Link, three.js sessions started but never received a frame (the headset showed its hourglass) while plain WebGL worked. So on a PC the page makes its graphics context VR-ready from the start and draws through the plain WebXR base layer instead of WebXR layers. With that, Stargazing runs over Link in Edge.

**If Enter VR doesn't appear or doesn't start** (the button says "No headset found yet", or VR fails with an error), first try Edge as above, then work down this list. The page keeps checking every few seconds, so you don't need to reload it after each step.

1. **Link has to be running.** In the headset you should see Link's own grey home, not the Quest's usual home. If the Link app on the PC doesn't list the headset as connected, fix that first (cable, or Air Link turned on in Quick Settings).
2. **Let Chrome use the headset.** In the Link app on the PC, under **Settings > General**, turn on **Unknown sources** (Chrome isn't a Meta Store app) and check that **OpenXR Runtime** says Meta Horizon Link is active.
3. **Start a separate Chrome for VR, with the right switches.** Make a desktop shortcut whose target is:
   `"C:\Program Files\Google\Chrome\Application\chrome.exe" --user-data-dir=C:\ChromeVR --force-webxr-runtime=openxr https://yuhengf.github.io/Stargazing/page_test.html`
   The separate profile folder (`--user-data-dir`) starts a fresh Chrome, so the switches apply even while your normal Chrome is open; switches added to an already running Chrome are silently ignored.
   If the button still doesn't work, Chrome's sandbox may be blocking Link: a Meta bug report says Link's connection can't be set up from inside the sandboxed process that Chrome uses for VR, and `--disable-features=XRSandbox` doesn't fix it, but `--no-sandbox` does. Add `--no-sandbox` to that shortcut only. It turns off Chrome's main security protection, so use that window just for this page, not for browsing.
4. **Laptops with two graphics chips:** in Windows **Settings > System > Display > Graphics**, set Chrome to **High performance**, so it runs on the same graphics card as Link.
5. **See what Chrome sees:** open `chrome://webxr-internals`. If no OpenXR runtime or device is listed there, the problem is between Chrome and Link, not this page. You can also try the official sample at https://immersive-web.github.io/webxr-samples/immersive-vr-session.html: if its button doesn't work either, it's the setup.
6. **Edge** uses the same engine and sometimes behaves differently; SteamVR as the OpenXR runtime is another fallback.

Once you press Enter VR, starting can be slow: Meta is looking into a delay of about a minute when Chrome starts WebXR over recent Link versions, so give it a moment before giving up.

**Checking a PC setup quickly.** Open [xrtest.html](https://yuhengf.github.io/Stargazing/xrtest.html) in the VR browser and press **Run the whole check**. It tries four kinds of VR session in turn (plain WebGL like the official sample, the 3D library, the Stargazing setup with and without floor tracking), waits up to two minutes for each, ends each by itself and keeps a log that survives crashes and reloads; **Copy the report** puts it on the clipboard. You don't have to wear the headset: leave it on the desk with Link running and the sensor between the lenses covered, so it stays awake. When a session gets stuck, closing the VR browser window or using **Restart Meta Horizon Link** in the Link app's settings is usually enough; a PC restart rarely is needed.

**What PC detail adds**

- **Real Gaia DR3 stars:** the 10 million brightest stars Gaia measured, down to G = 13.4, each with its own position, distance and colour. The page keeps its 871,000 AT-HYG stars (which include the brightest stars, too bright for Gaia to measure well) and adds the 9.13 million Gaia stars that aren't among them, so 10 million in all. You can pick 10 million (to G 13.4, 97 MB to download) or 5.4 million (to G 12.7, half that) in **Stars**. The files load the first time you choose them and stay loaded until you leave the page. The brighter Gaia stars also show in the telescope from Earth.
- **A sharper galaxy:** the Milky Way's disc texture at 4096 × 4096 (8.5 pc detail) and Andromeda's at 2048.
- **Three times the galaxy's own stars:** about 920,000, so the bulge, arms and globular clusters are denser.

Even with 11 million stars the page only hands the graphics card the ones that could be visible from where you are: about 70,000 from home, 220,000 near Polaris and 360,000 deep in the galaxy. On the headset's own browser the PC option is switched off.

**How the Gaia stars were prepared** ([scripts/pack_gaia.py](scripts/pack_gaia.py)): the 10 million brightest stars of a public Gaia DR3 repack (44.2 million stars with positive parallaxes, each with a colour and a distance estimate) were moved from Gaia's epoch 2016 back to 2000 with their proper motions, matched against the AT-HYG stars within 5″ (866,929 duplicates dropped), and given V magnitudes and B−V colours through formulas fitted to those matched stars (scatter 0.06 mag in V, 0.11 in B−V). Each star is stored in 8 bytes: direction to within 13″, distance to 0.01 %.

### Sharper picture on a PC

Three things decide how sharp the sky looks over Link: how many pixels the page draws, how many pixels Link sends to the headset, and how hard Link compresses them. A starfield is a worst case for video compression: thousands of points a pixel wide.

1. **Link's render resolution sets the size.** Edge never draws bigger than the size Link asks for: asking it for 3× still gave exactly Link's own size. So, on the PC, open the Meta Horizon Link app, go to **Devices**, choose the Quest 2, and drag **Render resolution** to the top (5408 × 2736 for both eyes, about 2720 × 2736 per eye, which matches the Quest 2's screen at the centre of the lens). The line under Enter VR on the PC screen shows the size each eye gets. The Debug Tool's **Pixels Per Display Pixel Override** had no effect on that size, even at 2.0, so the slider's top is the limit.
2. **Graphics memory.** At that size, with 10 million stars, an 8 GB laptop RTX 3070 ran out of graphics memory once (the headset showed a frozen grey shape and frames dropped; Task Manager's "Dedicated GPU memory" was nearly full while the PC's RAM was not). The page now leaves anti-aliasing off on a PC, which saves several hundred MB; turn it on in the Headset tab only if there is room. If the card still runs out, choose the 5.4 million star set or one notch lower on Link's slider. When the graphics card resets, the page now ends VR, so Link returns to its home; reload the page.
3. **Compression**, in the Oculus Debug Tool under Oculus Link. Start with everything at its default (0 for the numbers) and change one setting at a time, testing between changes:
   - **Link Sharpening:** Quality.
   - **Encode Bitrate (Mbps):** 0 is automatic. Try 250, then 350, on a USB cable; Air Link manages about 150 to 200. **Encode Dynamic Bitrate: Disabled** makes Link keep to the number you set.
   - **Encode Resolution Width:** leave it at 0 (automatic).

   These take effect after turning Link off and on in the headset. **If the headset shows staircases, flashing shapes or a frozen grey shape**, Link's video or the graphics card has given up: restart the headset, put the last setting back to 0 and lower Link's Render resolution one notch. That happened once on the laptop above with a 350 Mbps bitrate, Link's top resolution and 10 million stars, before the page turned anti-aliasing off on PCs. Some Debug Tool settings go back to their defaults after a restart.
4. **Use the cable rather than Air Link:** its higher bitrate keeps the faintest stars from smearing.
5. **A lower refresh rate** (72 or 90 Hz in the Link app) gives each frame more of the bitrate; the sky barely moves.

The PC screen shows the size each eye gets while you're in VR, under the Enter VR button.

---

## Controls

### Quest 2 controllers

Nothing appears in the middle of your view unless you ask for it: **tap A** for the help panel, **hold A** for the settings menu. Everything else (changing the time or brightness, switches, the telescope zoom, the ship's log) shows as a short note low in your view that fades after a moment.


| | Night sky | Travel | Sailing |
|---|---|---|---|
| **Left stick** | Turn the view · click: level it · hold: night eyes | Turn the view · click: level | Turn the view · click: level |
| **Right stick ↔** | Step time · during a time-lapse: its speed · nothing in the telescope | Cruise speed | Steer port / starboard |
| **Right stick ↕** | Brightness · in the telescope: zoom | Brightness | Brightness |
| **Right-stick click** | | Warp effect | Skip to dusk / dawn |
| **Right trigger** | Constellation lines · during a tour: next step | Fly where you point | Hold: quadrant (Polaris) |
| **Left trigger** | Sound | Fly backwards | Sound |
| **Grip** | Ground | 3D constellation lines | Constellation lines |
| **A** | Panel and help · **hold: settings menu** | Panel · hold: settings menu | Panel · hold: settings menu |
| **B** | Time speed (time-lapse: play/pause) · during a tour: stop it · **hold: sail** | Big stars | Clock speed · hold: leave the ship |
| **X** | Telescope on what you look at | Autopilot to what you look at | Chart |
| **Y** | Air glow · **hold: travel** | Home (again at Earth: land) · hold: leave travel | Compass rose → true position → off |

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
| `stars_gaia_01.txt` … `stars_gaia_10.txt` | 9.13 million Gaia DR3 stars for PC detail, brightest first, 8 bytes a star, base64 |
| `stars_pc_1.txt`, `stars_pc_2.txt` | An earlier PC star set (the rest of AT-HYG) that the page no longer uses |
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
| PC detail stars | [Gaia DR3](https://www.cosmos.esa.int/web/gaia/dr3), ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); taken from the [gaia-dr3-chunked](https://github.com/ngwnos/gaia-dr3-chunked) repack | CC BY-SA 3.0 IGO |
| Deep-sky objects | [OpenNGC](https://github.com/mattiaverga/OpenNGC) (Mattia Verga); Messier distances from [astropixels.com](https://astropixels.com/messier/messiercat.html) (Fred Espenak) | CC BY-SA 4.0 |
| Deep-sky photos | Digitized Sky Survey colour (STScI/AURA, Palomar Observatory, UK Schmidt) and Pan-STARRS DR1, cut out by the [CDS hips2fits](https://alasky.cds.unistra.fr/hips-image-services/hips2fits) service, Strasbourg | free for non-commercial use with credit |
| Satellite orbits | [CelesTrak](https://celestrak.org) (T.S. Kelso) element sets, propagated with [satellite.js](https://github.com/shashwatak/satellite-js) | data free to use; satellite.js MIT |
| Meteor showers | [International Meteor Organization](https://www.imo.net/resources/calendar/) meteor shower calendar | facts |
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
