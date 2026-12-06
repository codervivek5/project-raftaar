# project-raftaar
🚗 Project Raftaar — A DIY robotics project transforming an ordinary toy car into a fully functional remote-controlled car. Learning, experimenting, and building one wheel at a time.

## Docs

- [Build plan and parts list (India, INR prices)](docs/build-plan.md)
- Diagrams:
  - [Wiring diagram](docs/images/rc-car-wiring-diagram.png)
  - [Breadboard test circuit](docs/images/rc-car-breadboard-circuit.png)
  - [Parts layout in the car (top view)](docs/images/rc-car-parts-layout.png)

## Hardware at a glance

ESP32 (30-pin) · TB6612FNG motor driver · 2S 18650 pack with BMS and USB-C charger · MP1584 buck to 5 V.

## Regenerating the diagrams

The diagrams are drawn by Python scripts in `tools/diagrams/`:

```bash
pip install cairosvg
cd tools/diagrams
python3 wiring_diagram.py
python3 breadboard_circuit.py
python3 parts_layout.py
```
