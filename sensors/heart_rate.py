from machine import ADC, Pin
import time


class HeartRateSensor:
    def __init__(self, pin=15, threshold=2200):
        self.adc = ADC(Pin(pin))
        self.adc.atten(ADC.ATTN_11DB)

        self.threshold = threshold
        self.prev_value = 0

        self.last_beat_time = None
        self.last_trigger_time = 0

        self.intervals = []
        self.bpm = 0

        self.last_update_time = time.ticks_ms()

    def read_raw(self, samples=4):
        total = 0
        for _ in range(samples):
            total += self.adc.read()
            time.sleep_ms(2)
        return total / samples

    def update(self):
        value = self.read_raw()
        now = time.ticks_ms()

        crossed_up = self.prev_value < self.threshold and value >= self.threshold

        if crossed_up:
            if self.last_beat_time is not None:
                diff = time.ticks_diff(now, self.last_beat_time)

                # realistisk interval (40–150 BPM)
                if 400 <= diff <= 1500:
                    new_bpm = 60000 / diff

                    # 🔥 FIX 1: hvis vi ikke har opdateret i et stykke tid → accepter
                    if time.ticks_diff(now, self.last_update_time) > 3000:
                        self.intervals = [diff]

                    # 🔥 FIX 2: accepter større ændringer gradvist
                    if self.bpm == 0 or abs(new_bpm - self.bpm) < 40:
                        self.intervals.append(diff)

                        if len(self.intervals) > 5:
                            self.intervals.pop(0)

                        avg_interval = sum(self.intervals) / len(self.intervals)
                        self.bpm = 60000 / avg_interval
                        self.last_update_time = now

            self.last_beat_time = now

        self.prev_value = value

        return {
            "raw": value,
            "bpm": round(self.bpm, 1)
        }
