<img src="https://raw.githubusercontent.com/stefanodr/ha-omoda-obd/main/custom_components/omoda_obd/brand/icon@2x.png" alt="Omoda OBD" width="128">

# Omoda OBD for Home Assistant

[Italiano](README.it.md)

Receives the data of an Omoda car from the **Omoda OBD** Android app (OBD2 Bluetooth LE adapter) and creates the sensors and the car position in Home Assistant.

Unofficial project, not affiliated with Omoda or Chery. Tested only on an Omoda 5 HEV.

> The Android app will be published separately. The integration also accepts any client that sends the format below.

## Installation

Requires Home Assistant 2026.3 or newer.

**From HACS** (once the integration is in the default list): open HACS, search for **Omoda OBD**, download it and restart Home Assistant.

**As a custom repository** (until then):

1. HACS → ⋮ → *Custom repositories*
2. Repository: `https://github.com/stefanodr/ha-omoda-obd`, type: *Integration*
3. Search for **Omoda OBD**, download it and restart Home Assistant.

## Setup

1. *Settings → Devices & services → Add integration → Omoda OBD*
2. Choose the vehicle name. The entity ID prefix is optional.
3. Copy the address shown into the app.

The address is secret: anyone who has it can send data. With Nabu Casa it works away from home without opening ports. To see it again, use *Reconfigure* on the integration.

## Entities

- One sensor for each value, created the first time it arrives. Last values are kept after a restart.
- A `device_tracker` with the car position.

Renaming an entity is safe: it is never renamed back.

### Coming from the Torque integration

To keep the same entity IDs (history, dashboards, automations): remove the Torque integration first, then add this one with prefix `torque_vehicle`.

## Data format

`POST` to the webhook address:

```json
{"version": 1, "values": {"d": 50, "ff1006": 43.88, "ff1005": 10.3}}
```

Keys are OBD PIDs in hex or computed values, see [definitions.py](custom_components/omoda_obd/definitions.py).
