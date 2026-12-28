# Changelog

## 1.3.6

- Upstairs windows follow your measurements: the bedroom window is 2.40 × 0.90 m and sits higher in the wall, the spare room's front window is 2.20 × 1.50 m and its side window 0.70 × 0.70 m. Each window can now have its own sill and head height.

## 1.3.5

- Rooms follow your measurements: the garage is 6.00 m deep with its door set back under the upstairs, the laundry is 1.76 m front to back (so the lounge is 4.10 m from the front wall), and the spare room has its built-in cupboard.

## 1.3.4

- The map can sit inside Stimworld: picking a room there opens that place in Stimworld, and choosing a place in Stimworld highlights its room on the map.

## 1.3.3
- On a dashboard, admins also get Settings → Edit devices, so the dashboard can be the only floor map in the sidebar.

## 1.3.2
- The Floor map card loads the app's current version of the map, so dashboards pick up updates without clearing the browser's cache.

## 1.3.1
- Rooms are shaded as if under a ceiling: daylight comes in through windows and doors, and indoor light is less even.

## 1.3.0
- Phones: tapping a crowd of rings opens a short list of those devices to pick from, instead of spreading them over the map. Other rings dim while you pick, and while a ring is open.
- For people who aren't admins (a kiosk or wall tablet login): the app copies the map's code into /config/www/floor_map and keeps sensor.floor_map_devices up to date with your device list, so a dashboard can show the map with the Floor map card (`type: custom:unit1-floor-map-card`).

## 1.2.5
- Phones: tapping a ring now works. Rings answer the tap's click, as room names do, instead of press-and-lift events that some phones don't deliver to them.

## 1.2.4
- Desktop: a crowd of rings spreads as soon as the mouse arrives; a device's ring opens once the mouse rests on it for 0.1 s, and resting on a neighbour in the crowd switches to it.

## 1.2.3
- Desktop: rings open, or a crowd spreads, after the mouse rests still for 0.1 s.

## 1.2.2
- Phones: a tap now does one thing. The click a phone sends after a tap no longer opens a ring's menu and its details as well.
- Desktop: a ring opens, or a crowd spreads, once the mouse rests on it for a moment, not as it passes over.

## 1.2.1
- Rings close together spread out from further away (and neighbours of neighbours join in), so a group of three or more opens together.
- Fixed stray text such as "[object HTMLHeadingElement]" in some device panels.

## 1.2.0
- Settings button at the bottom left of the map: choose lighting (follow the sun, day or night) and jump to Edit devices.
- The lighting follows the real sun from Home Assistant's sun.sun: daylight from the sun's side by day, warm low light at dusk, moonlight and lamps at night.

## 1.1.1
- The starting furniture layout matches the latest arrangement.

## 1.1.0
- Your devices now come from the app's Configuration tab instead of being built in.
- Phones: the first tap on a crowded spot spreads the rings out and the second picks one; one finger moves the map; downstairs leaves the outside off; a button fits the map back to the screen.

## 1.0.0
- First release as a Home Assistant app: the floor map in the sidebar, live from Home Assistant, with three.js, icons and fonts included so it needs no internet.
