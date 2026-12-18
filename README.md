[README.md](https://github.com/user-attachments/files/36546776/README.md)
# Laptop-Beat-Synchronised-LEDs
ardunio plus python based song beat synchronised led lights
# Laptop Beat-Synchronised LED Lighting

Music-reactive lighting using an **Arduino Uno**, **WCMCU-2812B-8 (8 WS2812B LEDs)** and a Windows laptop.

The laptop captures its own playback audio using software loopback. Python measures short audio-energy peaks and sends `B` commands to the Arduino over USB serial. The Arduino flashes the LEDs in the selected colour mode.

**No microphone or extra sound sensor is required.**

## Features
- Audio-reactive flashes from laptop playback
- Five colour modes: white, red-orange, blue, rainbow, green/purple
- Push-button mode switching
- Gentle blue/cyan idle animation
- Adjustable beat sensitivity and flash cooldown

> This is lightweight audio-energy peak detection, not professional musical beat tracking. It may react to bass, snare or other loud transients. Results vary by song, volume and audio device.

## Components
- Arduino Uno
- WCMCU-2812B-8 addressable RGB LED module
- 220Ω resistor
- Momentary push button
- Regulated 5V supply for the LED module
- USB data cable and jumper wires

## Wiring

| Component pin | Connect to |
|---|---|
| LED DI/DIN | Arduino D3 through 220Ω resistor |
| LED VCC | Regulated 5V |
| LED GND | GND |
| Push button terminal 1 | Arduino D2 |
| Push button terminal 2 | GND |
| Arduino | Laptop USB |

Arduino GND and LED power-supply GND **must be common**. Connect to the LED input marked DI/DIN, not DOUT.

### Power safety
Eight LEDs at full white can draw substantial current. Use a regulated 5V supply with sufficient current capacity. The sketch limits brightness to 100/255. Disconnect power before changing wiring. Do not connect a separate supply's 5V output to the Uno 5V pin while also powering the Uno from USB unless you understand the power arrangement.

## How it works
1. Play music through the Windows default playback device.
2. Python captures the laptop output through a loopback audio input.
3. Python calculates RMS audio energy for each short block.
4. A sufficiently large rise over the recent average triggers a `B` message over USB serial.
5. Arduino receives `B` and flashes the eight LEDs.

## Software
- Arduino IDE 2
- Python 3.10 or newer recommended
- Arduino library: Adafruit NeoPixel
- Python packages: numpy, pyserial, soundcard

## 1. Install the Arduino library
In Arduino IDE, open **Sketch → Include Library → Manage Libraries**, search for **Adafruit NeoPixel**, and install it.

## 2. Upload the Arduino sketch
1. Open `arduino/Beat_Synced_LED/Beat_Synced_LED.ino`.
2. Connect the Uno to the laptop with a USB data cable.
3. Select **Tools → Board → Arduino AVR Boards → Arduino Uno**.
4. Select the correct port under **Tools → Port**.
5. Click **Verify**, then **Upload**.
6. Close Serial Monitor and Serial Plotter before running Python.

## 3. Install Python packages
Open Command Prompt in the project folder and run:

```bash
py -m pip install -r requirements.txt
```

If `py` is not recognised, install Python from python.org, enable **Add Python to PATH**, and reopen Command Prompt.

## 4. Find the Arduino COM port
Run:

```bash
py beat_sync.py --list-ports
```

Example output may show `COM3`. You can also check **Device Manager → Ports (COM & LPT)**.

## 5. Run the laptop beat detector
Replace COM3 with your actual port:

```bash
py beat_sync.py --port COM3
```

Then play a song through the Windows default output device. The LEDs should flash when audio-energy peaks are detected. Press **Ctrl+C** in Command Prompt to stop.

The script captures the default playback device. If you change speakers/headphones, stop and restart the script.

## Adjust sensitivity
Default threshold is `1.65`.

```bash
py beat_sync.py --port COM3 --threshold 1.65
```

- Misses too many beats: try `1.4`.
- Flashes too frequently: try `1.9` or `2.1`.
- To space flashes further apart:

```bash
py beat_sync.py --port COM3 --threshold 1.7 --cooldown 0.30
```

Cooldown is the minimum time between flashes in seconds.

## Button modes
Press the button on D2 to cycle through:
0. White
1. Red-orange
2. Blue
3. Rainbow
4. Green and purple

## Troubleshooting

**LEDs do not light**
- Check 5V and GND.
- Check DI/DIN → D3 through 220Ω.
- Confirm common ground.
- Confirm data is connected to DI, not DOUT.

**Upload fails**
- Select Arduino Uno and the correct COM port.
- Close other programs using the port.

**Python says the port is busy**
- Close Arduino IDE Serial Monitor/Plotter and any serial terminal.

**No COM port appears**
- Try a USB data cable and check Device Manager → Ports (COM & LPT).

**No audio detected**
- Make sure music is playing through the Windows default playback device.
- Check volume and mute settings.
- Restart the Python program after changing output devices.

**Too many/few flashes**
- Adjust `--threshold` and `--cooldown`.

## Repository layout

```text
Beat-Synced-LED-Lighting/
├── arduino/
│   └── Beat_Synced_LED/
│       └── Beat_Synced_LED.ino
├── beat_sync.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Upload to GitHub
1. Create a **Public** repository named `Beat-Synced-LED-Lighting`.
2. Upload the contents of this project folder, preserving the folder structure.
3. Add a real photo or short demo video after testing the circuit.
4. Repository description:

   `Laptop audio-reactive WS2812B LED lighting using Arduino Uno, Python audio loopback and USB serial beat detection.`

Suggested topics: `arduino`, `ws2812b`, `neopixel`, `python`, `audio-reactive`, `led`, `music-visualizer`.

## Limitations
- The Python program must stay running for laptop beat synchronisation.
- The Arduino sketch by itself cannot capture laptop audio.
- Audio-energy peaks are an approximation of beats, not guaranteed musical beat positions.
- This project assumes the wiring in the table above.

## Libraries
- [Adafruit NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
- [SoundCard](https://github.com/bastibe/SoundCard)
- [pySerial](https://pyserial.readthedocs.io/)
