# Smart Greenhouse Monitor: Final Report

> Fictional report written only to test BusFactor. Not a real team or real results.

**Course:** Embedded Systems (group project, team of four)

## 1. Sensor platform

We chose an ESP32 board instead of an Arduino Uno because the project needs Wi-Fi to send readings to the dashboard, and the ESP32 has it built in. The Uno would have needed an extra shield that costs more than the board itself.

---

## 2. Data transport

We send readings with MQTT instead of plain HTTP requests because the greenhouse Wi-Fi drops often, and MQTT keeps a small queue of messages and resends them when the connection returns. With HTTP we lost about one reading in five during our two-week trial.

---

## 3. Soil moisture filtering

We average the last ten soil moisture samples before showing a value because a single raw reading jumps by up to 15 percent when the sensor touches a root. The average removes the jumps and still reacts to real drying within about two minutes.

---

## 4. Watering rule

The pump starts only when the average moisture is below 30 percent and it has not run in the last six hours. We added the six hour pause because in the first test the pump ran every few minutes and flooded the tray.

---

## 5. Limitation

We tested the system in one greenhouse with tomato plants only, so we do not know if the 30 percent threshold works for other plants such as herbs.
