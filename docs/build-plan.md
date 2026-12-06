# RC Car Conversion: Build Plan and Parts List (India)

Prices checked on 6 Dec 2026. Live, editable version: [Claude Doc](https://claude.ai/artifact/PMr71wpZu8rWvRk4AW8Sn5).

## Summary and assumptions

The plan swaps the toy car's original receiver board for an ESP32 microcontroller, a TB6612FNG motor driver and a 2S lithium battery pack, so the car can be driven over Wi-Fi from a PC browser and over Wi-Fi or Bluetooth from a phone app. The core build fits a budget of roughly ₹1,500 to ₹2,000 before add-ons (see Cost summary).

The car's motors and size are not known yet, so the plan assumes:

- Two small brushed DC motors (typical 130 or 180 size), one for drive and one for steering, or one per side for tank-style steering.
- Motor voltage of 3 to 7.4 V and stall current under about 3 A per motor, which suits the TB6612FNG (1.2 A continuous, 3.2 A peak per channel per the [SparkFun hookup guide](https://learn.sparkfun.com/tutorials/tb6612fng-hookup-guide/all)).
- Enough room inside the body for a 70 × 35 mm ESP32 board, a 20 × 20 mm driver and a 2-cell 18650 holder.

If your car fails any of these, the next section says what to change.

## Check your car first

Open the car and note these five things before buying anything. Each answer can change a part in the list.

| What to check | How to check | If the answer is... | Change to the plan |
| --- | --- | --- | --- |
| Number of motors | Count motors and follow their wires | 2 (drive + steering) or 2 (left + right) | No change: one TB6612FNG drives both |
| | | 4 motors | Pair motors on each side in parallel, or buy a second driver |
| Steering type | Look at the front axle | Small DC motor with a spring return | Drive it from the second driver channel (left/right only, no angle) |
| | | No steering motor (fixed front wheels) | Tank steering: run left and right wheels at different speeds |
| | | You want proportional steering | Add an SG90 or MG90S servo (see Optional add-ons) |
| Battery the car used | Read the battery box | 2 × AA (3 V) or 4 × AA (4.8–6 V) | Motors are low-voltage: limit PWM in code so 7.4 V does not overheat them |
| Motor current | Measure with a multimeter in series while holding the wheel briefly | Under 1.2 A running, under 3 A stalled | TB6612FNG is fine |
| | | Above that | Use a higher-current driver such as a BTS7960 or DRV8871 instead |
| Free space | Measure the cavity under the body | Less than about 75 × 40 mm | Use a smaller ESP32-C3 or ESP32-S3 mini board |

## Core parts

The core parts cost ₹1,746 at the listed prices checked on 6 Dec 2026, before shipping. Prices are the sellers' sale prices with GST included, and they change often.

| Part | Why this one | Price (₹) | Seller |
| --- | --- | --- | --- |
| [ESP32 dev board, 30-pin, CP2102, USB-C](https://robocraze.com/products/esp32-development-board-with-cp2102-wifi-bluetooth-dual-core-30-pin) | Wi-Fi for PC control and Bluetooth/Wi-Fi for the phone; programs from Arduino IDE | 449 | Robocraze |
| [TB6612FNG dual motor driver](https://robocraze.com/products/tb6612fng-dual-dc-motor-driver) | Drives 2 motors, 1.2 A continuous and 3.2 A peak per channel, 2.5–13.5 V motor supply ([SparkFun guide](https://learn.sparkfun.com/tutorials/tb6612fng-hookup-guide/all)); runs cooler than an L298N | 154 | Robocraze |
| [Samsung INR18650-25R cell, 2500 mAh](https://aws.robu.in/?p=63398) × 2 | Branded high-drain cell (8C rating); two in series give 7.4 V nominal, 8.4 V full | 836 (418 each) | Robu |
| [18650 holder, 2 cells in series](https://robocraze.com/products/18650-2-cell-holder) | Lets you remove cells; swap for a spot-welded pack if the car vibrates a lot | 29 | Robocraze |
| [2S 10 A BMS protection board](https://www.flyrobo.in/2s-10a-7.4v-8.4v-18650-lithium-battery-protection-board) | Cuts off on over-charge, over-discharge and short circuit | 56 | Flyrobo |
| [2S 8.4 V 2 A USB-C charger module](https://robu.in/product/2s-8-4v-2a-18650-lithium-battery-charger-module-type-c) | Charges the pack from any 5 V USB-C phone charger | 117 | Robu |
| [MP1584 3 A adjustable buck converter](https://robocraze.com/products/smartelex-mini-mp1584-3a-adjustable-step-down-dc-dc-buck-converter-module) | Steps 7.4–8.4 V down to 5 V for the ESP32 and a servo | 105 | Robocraze |

Also needed, not priced here: a small slide or rocker switch, jumper wires, 22 AWG wire for motor power, heat-shrink, double-sided foam tape and a soldering iron. Buy 18650 cells from a known seller; unbranded cells often overstate capacity.

Alternative ESP32: the [38-pin board on Robu at ₹428](https://robu.in/product/esp32-38pin-development-board-wifibluetooth-ultra-low-power-consumption-dual-core) works the same but is longer. Alternative driver: [Quartz Components lists the TB6612FNG at ₹131](https://quartzcomponents.com/products/tb6612fng-dual-dc-motor-driver-module).

## Wiring

Power flows battery → BMS → switch → two branches: one straight to the motor driver, one through the buck converter to the ESP32. All grounds join at one point.

![Wiring diagram](images/rc-car-wiring-diagram.png)

**Power path**

1. Two cells in the series holder connect to the BMS: pack negative to B−, the middle joint to BM, pack positive to B+.
2. BMS P+ goes to the switch; BMS P− is the system ground.
3. The USB-C charger's output also goes to BMS P+ and P−. Charge with the switch off.
4. After the switch, battery positive (7.4–8.4 V) feeds TB6612FNG VM and the MP1584 input.
5. Set the MP1584 output to 5.0 V with a multimeter **before** connecting anything, then feed the ESP32 VIN (5V) pin.
6. The ESP32's 3.3 V pin powers TB6612FNG VCC (logic).

**Signal connections** (suggested pins; the firmware will use these)

| From | To | Note |
| --- | --- | --- |
| ESP32 GPIO25 | TB6612 PWMA | Drive motor speed |
| ESP32 GPIO26 / GPIO27 | TB6612 AIN1 / AIN2 | Drive motor direction |
| ESP32 GPIO14 | TB6612 PWMB | Steering motor power |
| ESP32 GPIO33 / GPIO32 | TB6612 BIN1 / BIN2 | Steering left/right |
| ESP32 GPIO13 | TB6612 STBY | High = driver on |
| TB6612 AO1 / AO2 | Drive motor | Swap wires if it runs backwards |
| TB6612 BO1 / BO2 | Steering motor | |
| Battery + via 100 kΩ / 47 kΩ divider | ESP32 GPIO34 | Reads battery voltage; 8.4 V becomes about 2.7 V |

Avoid GPIO0, 2, 4, 5, 12 and 15 for these jobs, because they are boot strapping pins, and never use GPIO6–11, which connect to the onboard flash. GPIO34 is used for the battery reading because it is on ADC1; ADC2 pins give no valid readings while Wi-Fi is on ([Random Nerd Tutorials pinout reference](https://randomnerdtutorials.com/esp32-pinout-reference-gpios/)).

### Breadboard test layout (Stage 3)

![Breadboard circuit](images/rc-car-breadboard-circuit.png)

### Where each part sits in the car

![Parts layout, top view](images/rc-car-parts-layout.png)

## Optional add-ons

Each add-on below can be added after the car drives; none changes the core wiring.

| Add-on | What it adds | Wiring | Price (₹) | Seller |
| --- | --- | --- | --- | --- |
| [5 mm white LEDs, pack of 10](https://robocraze.com/products/5mm-white-led-pack-of-10) | Headlights; use red LEDs for brake lights | GPIO22 and GPIO23, each through a 220 Ω resistor | 31 | Robocraze |
| [SG90 micro servo](https://robocraze.com/products/sg90-micro-servo-motor) | Proportional steering angle instead of full left/right | Signal to GPIO18, power from the 5 V buck output (3.0–7.2 V rated) | 182 | Robocraze |
| [HC-SR04 ultrasonic sensor](https://robocraze.com/products/ultrasonic-sensor-hc-sr04) | Auto-brake before obstacles, 2–400 cm range | 5 V power; TRIG to GPIO19; ECHO to GPIO21 through a 1 kΩ / 2 kΩ divider (ECHO outputs 5 V, ESP32 pins take 3.3 V) | 75 | Robocraze |
| [ESP32-CAM board with OV2640/OV3660 camera](https://quartzcomponents.com/products/esp32-camera-development-board-wifi-bluetooth-with-ov2640-camera-module) | First-person video stream to the PC or phone | Separate board on the 5 V buck output; streams over its own Wi-Fi | 815 | Quartz Components |
| Wheel speed sensor (LM393 slot type) + encoder disc | Measured speed and distance | Digital output to GPIO35 (input-only pin) | Not verified | — |

Speed control itself needs no extra part: the TB6612FNG already varies motor speed through PWM from the ESP32.

## Staged build order

1. **Inspect and measure the car.** Fill in the Check your car first table. Remove the old receiver board but keep the motors, switch and wheels. Label each motor's wires.
2. **Bench-test the power system.** Assemble cells, holder, BMS, switch and charger off the car. Charge to 8.4 V, then set the MP1584 to 5.0 V with no load attached.
   - Pass: multimeter reads 7.4–8.4 V at the switch and 5.0 V at the buck output.
3. **Bench-test the ESP32 and motor driver.** Power the ESP32 from USB first, wire the TB6612FNG and run a test sketch that spins each motor both ways at low PWM.
   - Pass: both motors run in both directions and the driver stays cool to the touch.
4. **Install in the car and add Wi-Fi control.** Mount parts with foam tape, switch the ESP32 to battery power, then load firmware that serves a control page on Wi-Fi so you can drive from a PC browser.
   - Pass: drive and steer from the PC for 10 minutes without resets.
5. **Add the phone app and add-ons.** Add phone control, then add lights, servo, ultrasonic auto-brake, battery-level display and camera one at a time.

## Cost summary

| Group | Parts | Total (₹) |
| --- | --- | --- |
| Core | ESP32, TB6612FNG, 2 × Samsung 25R, holder, BMS, charger, buck converter | 1,746 |
| Lights, steering servo, ultrasonic | 10 LEDs, SG90, HC-SR04 | 288 |
| Camera | ESP32-CAM board | 815 |
| **All priced parts** | | **2,849** |

Before shipping, wires and tools.

## Not verified

- Wheel speed sensor price: the seller page failed to load.
- Which camera sensor the ₹815 Quartz Components price covers.
- The car's motor voltage, current and count: these must be measured.
- Prices: all are sale prices seen on 6 Dec 2026 and may change or go out of stock.
