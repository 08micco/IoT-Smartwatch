from machine import ADC, Pin
import time


class Accelerometer:
    def __init__(self, x_pin=34, y_pin=39, z_pin=36):
        self.x_adc = ADC(Pin(x_pin))
        self.y_adc = ADC(Pin(y_pin))
        self.z_adc = ADC(Pin(z_pin))

        for adc in (self.x_adc, self.y_adc, self.z_adc):
            adc.atten(ADC.ATTN_11DB)

        # offsets (baseline)
        self.x_offset = 0
        self.y_offset = 0
        self.z_offset = 0

    def _avg_read(self, adc, samples=10, delay_ms=2):
        total = 0
        for _ in range(samples):
            total += adc.read()
            time.sleep_ms(delay_ms)
        return total / samples

    def calibrate(self, samples=50):
        print("Calibrating accelerometer...")
        time.sleep(1)

        self.x_offset = self._avg_read(self.x_adc, samples=samples)
        self.y_offset = self._avg_read(self.y_adc, samples=samples)
        self.z_offset = self._avg_read(self.z_adc, samples=samples)

        print("Calibration done:")
        print("Offsets:", self.x_offset, self.y_offset, self.z_offset)

    def read_xyz(self, samples=10):
        x = self._avg_read(self.x_adc, samples=samples)
        y = self._avg_read(self.y_adc, samples=samples)
        z = self._avg_read(self.z_adc, samples=samples)

        return {
            "x_raw": x,
            "y_raw": y,
            "z_raw": z,
            "x_norm": x - self.x_offset,
            "y_norm": y - self.y_offset,
            "z_norm": z - self.z_offset
        }
