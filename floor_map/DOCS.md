# Floor Map

A 3D night-time floor map of Unit 1, seen from above, with a ring over every device you list.

## Using it

- **Tap a ring** to control that device: its most-used actions sit round the ring; tap the middle for everything it can do.
- **Crowded spots:** on a phone, the first tap spreads nearby rings out so you can see them; the next tap picks one.
- **Tap a room** (or its name) to list only that room's devices.
- **Both / Downstairs / Upstairs** choose which floor to show. On a phone, upstairs sits above downstairs and the outside is left off. One finger moves the map, two pinch to zoom, and the round button fits it back to the screen.
- **Settings** (the gear at the bottom left): lighting follows the sun by default, from Home Assistant's `sun.sun`, or choose always day or always night. **Edit devices** opens this app's Configuration tab.
- **Edit furniture** moves, turns and resizes furniture; devices on furniture move with it. Ctrl+Z undoes.

The map uses the Home Assistant sign-in of whoever opens it, so it can do only what that person can do. Moves you make on the map are saved to your Home Assistant user.

## Adding your devices

Open the **Configuration** tab, choose **⋮ → Edit in YAML**, and list your devices under `devices`. Save, then reopen the map.

```yaml
devices:
  - entity: light.desk_lamp
    name: Desk lamp
    kind: light
    room: cosy
    x: 1.8
    z: 4.6
    height: 2.4
    colour: "#9d8cff"
    can_colour: true
    actions: "Mood/Calm|Calm evening=script.calm_evening; Mood/Bright|Bright and cool=script.bright_cool"
```

| Field | Needed | What it does |
|---|---|---|
| `entity` | yes | The Home Assistant entity, e.g. `light.kitchen` |
| `kind` | yes | What to draw and which controls to offer: `light`, `grow`, `ac`, `dyson`, `tv`, `screen`, `speaker`, `plug`, `router`, `vacuum`, `dishwasher`, `dryer`, `projector`, `camera`, `battery`, `garagedoor` |
| `room` | yes | `garage`, `wc`, `laundry`, `kitchen`, `lounge` (downstairs), `bath`, `hall`, `cosy`, `bedroom` (upstairs) or `out` |
| `x`, `z` | yes | Where it is, in metres from the top-left corner of the plan (x across, z down). You can drag it into place on the map afterwards: choose **Edit** on its ring |
| `name` | | The label; the entity's id if left out |
| `height` | | Metres above the floor (ceiling lights about 2.4) |
| `face` | | Which way a wall unit faces: `up`, `down`, `left` or `right` |
| `colour` | | The colour of its light on the map, e.g. `"#ffd28a"` |
| `can_colour` | | `true` to offer colours for a light |
| `icon` | | A [Tabler icon](https://tabler.io/icons) for its ring, e.g. `ti-movie` |
| `group` | | Lights that belong to it, comma-separated |
| `power` | | An entity that says whether it is really on (an infrared device's helper, a smart plug) |
| `power_on`, `power_off` | | A script or switch to use for On and Off instead of the device itself |
| `power_either` | | `true` if the device counts as on when either it or `power` says so |
| `related` | | Other entities that go with it, as `key=entity`, comma-separated. Used keys: `batt` (vacuum battery); `op`, `prog`, `fin`, `door`, `salt`, `rinse`, `stop`, `start` (dishwasher); `fan`, `aq`, `reset` (Dyson); `dome`, `laser`, `preset` (galaxy projector; `preset` is the start of its colour-script names) |
| `actions` | | Extra buttons on the ring, separated by `;`. Each is `Label=entity`, or `Group/Label=entity` to gather several under one button, with an optional longer description after a `\|`. Scripts and scenes run, buttons press, automations trigger, anything else toggles |

## On a dashboard, for people who aren't admins

Home Assistant shows apps only to admins. For anyone else, such as a kiosk or wall tablet login, the app copies the map's code (the same files as in this repository, nothing private) to `/config/www/floor_map`, and keeps `sensor.floor_map_devices` up to date with your device list. To show the map on a dashboard:

1. Add the resource `/local/floor_map/floor-map-card.js?v=<this app's version>` (Settings → Dashboards → ⋮ → Resources, type *JavaScript module*).
2. Add a view of type **Panel** with the card `type: custom:unit1-floor-map-card`.

The map then uses the sign-in of whoever is looking at it, and their own saved layout.
