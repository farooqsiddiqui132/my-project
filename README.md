# Smart Parking System (Starter Project)

A beginner-friendly project exploring how software can track parking-slot availability. This first version is a **console simulation**; it does not yet use real sensors or an ESP32.

## Goals
- Display parking slots as available or occupied.
- Let a user park or remove a vehicle by selecting a slot.
- Show how many slots are free.
- Build a foundation for a future IoT version using ESP32 and distance sensors.

## Requirements
- Python 3.10 or later

## Run
```bash
python smart_parking.py
```

## Current status
- [x] Basic console simulation planned
- [ ] Slot availability menu
- [ ] Input validation and testing
- [ ] ESP32 / sensor integration (future work)

## Scope and limitations
This version uses simulated slot states stored in memory. It is for learning and demonstration, not a production parking system. Sensor integration, persistent storage, authentication, and a web dashboard are not implemented yet.
