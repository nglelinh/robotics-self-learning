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


## Open-source platforms (supplementary)

Hardware and software platforms you can read, build from, or use as a later project. They complement the Capstone kits; none replaces the course robot.

- *[Berkeley Humanoid Lite](https://lite.berkeley-humanoid.org/)* (UC Berkeley Hybrid Robotics). An open-source, 3D-printed humanoid, 0.8 m tall and 16 kg, with a hardware cost under 5,000 USD at U.S. market prices (add shipping and tax if you source parts in Vietnam). Two sizes of modular 3D-printed cycloidal gearbox actuators (6512 and 5010); the remaining parts are off-the-shelf from e-commerce. An Intel N95 mini PC in the torso talks to the joints over four 1 Mbps CAN 2.0 buses. Locomotion is trained with reinforcement learning. The RSS 2025 paper reports zero-shot sim-to-real transfer of an Isaac Gym policy; the current codebase trains in Isaac Lab, checks the policy in MuJoCo, then deploys on the robot. Teleoperation uses SteamVR. Code is MIT; other assets are CC BY-SA 4.0. Paper: [arXiv:2504.17249](https://arxiv.org/abs/2504.17249), [RSS 2025](https://www.roboticsproceedings.org/rss21/p062.pdf). Code: [HybridRobotics/berkeley-humanoid-lite](https://github.com/HybridRobotics/berkeley-humanoid-lite). Docs: [GitBook](https://berkeley-humanoid-lite.gitbook.io/docs). [Video](https://www.youtube.com/watch?v=dIdJGkMDFl4). [Russian overview (Habr)](https://habr.com/ru/articles/905654/). Release v1.1.0 is dated 2025-09-07. A 60-hour durability test saw backlash grow from wear; the v1.1.0 notes say a planned V2 is exploring off-the-shelf actuators because the printed cycloidal units are too fragile for high-performance work. A cycloidal-ratio check is in lesson 06-03; a sim-to-real reading activity is in lesson 10-05. As of 2026-11-30 the repo had about 2.3k stars.

## Simulation assets and tools (supplementary)

Libraries and generators that feed Isaac Sim or Isaac Lab. They are optional; the Capstone robot and Gazebo path in the core weeks do not depend on them. A practical hardware and cloud guide is the optional lesson [Home simulation lab]({% multilang_post_url contents/chapter12/12_08_home_simulation_lab %}).

- *[SimReady Central](https://huggingface.co/spaces/nvidia/simready-central)* (NVIDIA, currently Alpha; announced 2026-10-21). A free, ungated library of more than 2,000 simulation-ready OpenUSD assets on Hugging Face, including arms and grippers from FANUC, Franka, Robotiq, Universal Robots, and other OEMs, plus warehouse and AI-factory equipment. A SimReady asset already carries collision geometry, mass and friction, joints with limits and drives, semantic labels, and materials. Profiles and the `simready-validate` tool are in [SimReady Foundation](https://github.com/NVIDIA/simready-foundation). Find assets through the [Hugging Face Space](https://huggingface.co/spaces/nvidia/simready-central), the `simready-search` package, or the Isaac Sim Asset Search extension (CC-BY-4.0 packages only in that browser). Many assets are CC-BY-4.0, but licenses vary (some FANUC packages are Apache-2.0; some UR packages need a careful read) — check each asset before use. Announcement: [Hugging Face blog](https://huggingface.co/blog/nvidia/simready-central-assets-robotics-ai-factories). Pick-and-place walkthrough: [UR17G + Robotiq 2F-140](https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place). Docs: [SimReady Central Library](https://docs.omniverse.nvidia.com/simready/latest/simready-central.html). Classroom uses are noted in lessons 10-05 and 12-01.
- *[NVIDIA AI Blueprint: 3D Object Generation](https://github.com/NVIDIA-AI-Blueprints/3d-object-generation)* (Apache-2.0). A Windows-only local workflow: a text prompt goes through Qwen3-4B, then SANA Sprint, then TRELLIS, and writes a textured `.glb` you can import into Blender (4.2+). Official GPU list: RTX 4080 / 4090 / 5080 / 5090 / RTX 6000 Ada; 48 GB of system RAM is recommended. The `.glb` is **not** SimReady: it has no USD physics, collision, mass, joints, or semantic labels. To use it in Isaac Sim you still need a USD conversion and a physics pass, then validation (see [Five steps to create SimReady assets](https://developer.nvidia.com/blog/5-steps-to-create-simready-assets-for-robotics-with-frontier-ai-models/)). Useful later for randomizing props, not as a substitute for OEM robot assets from SimReady Central.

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
