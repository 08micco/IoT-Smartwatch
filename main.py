# Pin mapping:
# Heart rate  -> A4 -> GPIO15
# Temp        -> A3 -> GPIO35
# Accel X/Y/Z -> A0/A1/A2 -> GPIO34/39/36

import time
from sensors.temperature import TemperatureSensor
from sensors.accelerometer import Accelerometer
from sensors.heart_rate import HeartRateSensor

DEVICE_ID = "watch01"

temp_sensor = TemperatureSensor(pin=35, scale_factor=2.0)
acc_sensor = Accelerometer(x_pin=34, y_pin=39, z_pin=36)
heart_sensor = HeartRateSensor(pin=15, threshold=2200)

# 🔥 CALIBRATION
acc_sensor.calibrate()

last_print = time.ticks_ms()

while True:
    now = time.ticks_ms()

    # Puls skal opdateres ofte
    heart = heart_sensor.update()

    if time.ticks_diff(now, last_print) >= 1000:
        temp = temp_sensor.read_celsius(samples=20)
        acc = acc_sensor.read_xyz(samples=10)

        payload = {
            "device_id": DEVICE_ID,
            "timestamp_ms": now,
            "temperature": {
                "raw": round(temp["raw"]),
                "celsius": round(temp["celsius"], 2)
            },
            "heart_rate": {
                "raw": round(heart["raw"]),
                "bpm": heart["bpm"]
            },
            "accelerometer": {
                "x_raw": round(acc["x_raw"]),
                "y_raw": round(acc["y_raw"]),
                "z_raw": round(acc["z_raw"]),
                "x_norm": round(acc["x_norm"]),
                "y_norm": round(acc["y_norm"]),
                "z_norm": round(acc["z_norm"])
            }
        }

        print("------ SENSOR DATA ------")
        print(payload)
        print("-------------------------\n")

        last_print = now

    time.sleep_ms(20)
