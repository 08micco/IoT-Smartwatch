from machine import ADC, Pin
import time


class TemperatureSensor:
    def __init__(self, pin=35, vref=3.3, scale_factor=2.0):
        self.adc = ADC(Pin(pin))
        self.adc.atten(ADC.ATTN_11DB)
        self.vref = vref
        self.scale_factor = scale_factor

    def read_raw(self, samples=20, delay_ms=5):
        total = 0
        for _ in range(samples):
            total += self.adc.read()
            time.sleep_ms(delay_ms)
        return total / samples

    def read_celsius(self, samples=20):
        raw = self.read_raw(samples=samples)

        # spænding set af ESP32 ADC
        voltage_adc = raw * (self.vref / 4095.0)

        # korriger hvis gravity board / input halverer signalet
        sensor_voltage = voltage_adc * self.scale_factor

        # LM35: 10 mV per °C
        celsius = sensor_voltage * 100.0

        return {
            "raw": raw,
            "voltage_adc": voltage_adc,
            "sensor_voltage": sensor_voltage,
            "celsius": celsius
        }
