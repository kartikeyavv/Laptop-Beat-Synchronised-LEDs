import argparse
import time
import sys
import numpy as np
import serial
import serial.tools.list_ports
import soundcard as sc

def show_ports():
    ports = list(serial.tools.list_ports.comports())
    if not ports:
        print("No serial ports found. Connect Arduino using a USB data cable.")
    for p in ports:
        print(f"{p.device}: {p.description}")

def main():
    parser = argparse.ArgumentParser(description="Laptop audio beat detector for Arduino LEDs")
    parser.add_argument("--port", help="Arduino COM port, e.g. COM3")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--threshold", type=float, default=1.65,
                        help="Sensitivity multiplier; try 1.4 to 2.1")
    parser.add_argument("--cooldown", type=float, default=0.22,
                        help="Minimum seconds between flashes")
    parser.add_argument("--list-ports", action="store_true")
    args = parser.parse_args()

    if args.list_ports:
        show_ports()
        return
    if not args.port:
        parser.error("Specify --port COM3 (replace with your Arduino COM port).")

    try:
        board = serial.Serial(args.port, args.baud, timeout=0.05)
    except serial.SerialException as e:
        print(f"Cannot open {args.port}: {e}")
        print("Close Arduino Serial Monitor/Plotter and check the COM port.")
        sys.exit(1)

    time.sleep(2)  # Uno resets when serial connection opens
    board.reset_input_buffer()
    try:
        speaker = sc.default_speaker()
        if speaker is None:
            raise RuntimeError("No default playback device found.")
        loopback = sc.get_microphone(id=str(speaker.name), include_loopback=True)
        print(f"Capturing laptop output: {speaker.name}")
        print("Play a song. Press Ctrl+C to stop.")
        sample_rate, block_size = 44100, 1024
        history, last_beat, count = [], 0.0, 0

        with loopback.recorder(samplerate=sample_rate, channels=2) as recorder:
            while True:
                audio = recorder.record(numframes=block_size)
                if audio is None or len(audio) == 0:
                    continue
                mono = np.mean(audio, axis=1)
                rms = float(np.sqrt(np.mean(np.square(mono))) + 1e-9)

                if len(history) >= 12:
                    baseline = float(np.mean(history))
                    now = time.monotonic()
                    if (rms > baseline * args.threshold and rms > 0.012
                            and now - last_beat >= args.cooldown):
                        board.write(b"B\n")
                        last_beat = now
                        count += 1
                        print(f"Beat {count:04d} | audio energy {rms:.4f}")

                history.append(rms)
                if len(history) > 45:
                    history.pop(0)
    except KeyboardInterrupt:
        print("\nStopped.")
    except Exception as e:
        print(f"Audio/serial error: {e}")
        print("Check Windows playback device and loopback availability.")
    finally:
        board.close()
        print("Serial port closed.")

if __name__ == "__main__":
    main()
