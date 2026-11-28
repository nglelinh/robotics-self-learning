---
layout: post
title: "reference"
chapter: "26"
order: 1
owner: "Your Name"
lang: en
---

# References and Resources

This page contains references and resources for the course. Add your own references as needed.

## Interactive 3D labs (supplementary)

Free browser-based labs that complement the hands-on chapters. They run in the browser with Three.js; no hardware is required. Use the board labs to preview a circuit before wiring it, RoverKit to walk through a first robot-car build and an ultrasonic avoidance loop, and Teardown to generate an offline 3D mechanism you can take apart.

- *[Learn ESP32](https://learn-esp32.vercel.app/)* (Dilum Sanjaya). 20 beginner lessons on a 3D ESP32 board: LEDs, buzzer, Wi-Fi, Bluetooth, ESP-NOW, distance sensing, wheels, ultrasonic radar, pick-and-place. Vietnamese available. Matches the course default MCU (ESP32).
- *[Learn Arduino](https://learn-arduino-red.vercel.app/)* (Dilum Sanjaya). 16 beginner lessons on a 3D Arduino Uno: LED, button, potentiometer, LDR, HC-SR04, buzzer, DC motor via transistor, TMP36, servo, stepper, soil sensor + OLED, FSR, final distance + traffic-light project. [Vietnamese version](https://learn-arduino-red.vercel.app/vi/). Same API as the Arduino Mega 2560 used as the 5 V bench reference.
- *[Robotics Lab](https://robotics-lab-app.vercel.app/)*. Eight boards (Uno, Nano, Mega 2560, ESP32, NodeMCU, Pico, STM32 Blue Pill, Raspberry Pi 4) in 3D with part-by-part lessons, a "find the part" quiz, take-apart/solder-back assembly, and a comparison table (MCU, logic voltage, price). Useful for choosing a board and remembering 3.3 V vs 5 V logic. The wiring workbench was still under construction as of 2026-11-21.
- *[Things Workshop](https://www.things-workshop.com/)* (Cameron Priest). Interactive 3D mechanism explainers; most relevant: [How many joints does a robot arm need?](https://www.things-workshop.com/explore/how-many-joints-does-a-robot-arm-need/) and [Inside a robotic actuator](https://www.things-workshop.com/explore/actuator-explorer/).
- *[RoverKit](https://roverkit.vercel.app/#parts)* (Dilum Sanjaya). A ten-step 3D assembly guide and in-browser simulator for a 4WD robot car (Arduino UNO or ESP32, L9110S, four TT motors, HC-SR04 on an SG90 servo). The arena is 3×3 m; drive with WASD or run Auto obstacle avoidance (scan right, then left, turn toward the side with more room). Vietnamese UI available. Intro-level: open-loop, no encoders or IMU, and L9110S is a weaker driver than the TB6612 used in the course. The Auto decision flow is discussed in lesson 04-05. UNO sketches are largely portable to the Arduino Mega 2560 used as the 5 V bench board; the course default brain remains the ESP32.
- *[Teardown](https://github.com/elvarofficial/teardown)* (elvarofficial, MIT). A Claude Code skill that turns a text prompt into a single offline HTML page (~800 KB, three.js): the machine explodes and reassembles, a click opens the working subsystem, and a live data panel follows the motion. Kinematics use real dimensions driven by one input (crank angle, stroke, or wind). Lighting is GTAO + bloom. Built-in demos: a V8 engine, Cessna 337 landing gear (rack-and-pinion), and a 20-leg Strandbeest; official showcase robots include the bee Mellis HB-7, the scorpion Telson SC-8, and the octopus Pelagos OC-8. Install with `npx skills add elvarofficial/teardown -g -a claude-code` (Node.js 20+), then run `npm install && npx playwright install chromium` once in the installed folder. The three official demos can be built with Node alone (`node sims/build.mjs cessna-live`, and likewise for `v8-live` and `strandbeest-live`). Video capture uses Playwright + Chromium, then ffmpeg at 60 fps; audio is synthesized in Python. Built on [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) (MIT). Numbers in the panel come from an AI-written model, so verify them against a textbook or a hand calculation before using them in class. A classroom check against the rack-travel formula is in lesson 06-04. [Usage guide](https://danielthegoldman.com/guides/teardown/en/). [Short intro reel](https://www.facebook.com/reel/1442856421362380/). As of 2026-11-28 the repo had about 4.3k stars.


## Textbooks

1. Author, A. (Year). *[Book Title](https://example.com)*. Publisher.
2. Author, B. (Year). *[Another Book Title](https://example.com)*. Publisher.

## Online Courses and Lectures

3. Instructor, C. (Year). *[Course Title](https://example.com)*.
4. University. *[Lecture Series](https://example.com)*.

## Papers and Articles

5. Author, D. et al. (Year). *[Paper Title](https://example.com)*. Journal Name, Vol. X, pp. XXX-XXX.
6. Author, E. (Year). *[Article Title](https://example.com)*.

## Online Resources

7. Wikipedia. *[Topic Name](https://en.wikipedia.org/wiki/Topic)*.
8. Documentation. *[Tool/Library Name](https://example.com)*.

## Additional Materials

9. Author, F. (Year). *[Tutorial/Guide Title](https://example.com)*.
10. Organization. *[Resource Name](https://example.com)*.

---

**Note**: Replace these placeholder references with actual references relevant to your course content.
