---
layout: post
title: "Home simulation lab"
chapter: "12"
order: 8
owner: "Nguyen Le Linh"
lang: en
categories:
  - chapter12
lesson_type: optional
draft: false
---

Estimated time: **40–60 minutes** to read and pick one path that matches the machine you already have. This lesson does not ask you to buy a workstation or rent a GPU during the core course weeks.

This is a generic guide for learners who have finished the course path: when you need Isaac Sim, when Isaac Lab or MuJoCo is enough, and the first hardware step if you later want a humanoid. It does **not** replace the Capstone kit, it is not required for the Chapter 12 checklist, and it is not a shopping list you must follow part by part.

## Learning objectives

By the end you can tell the four paths apart (no NVIDIA GPU / Mac, hourly cloud GPU, a 16 GB entry card, and the official Isaac Sim “Good” tier), state the official Isaac Sim baseline correctly, and write down one first experiment that fits your machine. You also know why a full humanoid is the wrong first build.

## Prerequisites

You have read lesson 12-05 and chosen a direction for the coming month. If you care about sim-to-real, revisit lesson 10-05. You do not need Isaac Sim installed.

## Four paths, in brief

Isaac Sim and Isaac Lab do **not** share the same hardware floor.

- **Isaac Sim** (scene authoring, RTX rendering, Asset Search): the official [requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html) (the “latest” docs as of 2026-11-30) list a minimum x86_64 workstation as Ubuntu 22.04 or 24.04, or Windows 11; 32 GB RAM; about 50 GB of SSD; and a GeForce **RTX 4080** with **16 GB** VRAM. The “Good” column is an RTX 5080 (the table still shows 16 GB VRAM, at the named GPU class). GPUs **without RT Cores** (A100, H100) **are not supported**. Ubuntu 22.04 is deprecated and will be removed in a later release; Windows 10 is not supported. The Isaac Sim container runs only on Linux. Isaac Lab training on top of Isaac Sim usually needs extra RAM and VRAM.
- **Isaac Lab** (Newton/Warp by default, Isaac Sim optional): the [install guide](https://docs.nvidia.com/isaaclab/isaac-lab/installation) says the default training stack needs an NVIDIA GPU that is **Turing or newer** (compute capability 7.5+). Headless Newton simulation **does not require RTX**. The RTX 4080 floor above applies only when you want RTX rendering or an Isaac Sim workflow.

Pick **one** path. Do not stand up all four at once.

### 1. A Mac, or any machine without an NVIDIA GPU

You can still learn most of the simulation ideas.

- Inspect OpenUSD files (mass, joints, collision) with `usdview` or `usd-core`, and look at meshes in Blender. That is asset reading, not a full physics run in Isaac Sim — treat it as a preview.
- Run **sim-to-sim** in MuJoCo, for example a [Berkeley Humanoid Lite](https://lite.berkeley-humanoid.org/) policy check from the project docs (lesson 10-05).
- Browse [SimReady Central](https://huggingface.co/spaces/nvidia/simready-central), read each package’s profile report, and note the license before you download.

When you need a real Isaac Sim session or a heavy training run, use path 2 by the hour, then shut the instance down.

### 2. Rent a cloud GPU

This fits a few Isaac Sim or Isaac Lab sessions before you buy a tower.

A practical card is the **L40S** (48 GB, with RT Cores — not an A100 or H100). Public [RunPod](https://www.runpod.io/pricing) list prices were about **USD 0.79/hour** (Community Cloud) and **USD 1.09/hour** (Secure Cloud) as of 2026-11-30; other hosts such as Brev were often around **USD 1.1–1.2/hour**. Rates move by day and region: recheck the vendor page before you start, stop the machine when you finish, and read the terms, region, and account rules.

Do not pick an A100 or H100 for Isaac Sim. Keep the course habit: do not leave a training job running unattended for hours.

### 3. Entry tier — a 16 GB card at home

Isaac Sim’s official VRAM floor is 16 GB, but the named GPU is an **RTX 4080**. A cheaper 16 GB card (for example an RTX 5060 Ti 16 GB) **meets the VRAM number** but is **not** in NVIDIA’s “Minimum” GPU column; treat it as an experiment box for headless Isaac Lab and light scenes, not a promise that every Isaac Sim tutorial will run. An RTX 5070 12 GB **misses** the 16 GB floor.

Approximate list prices on GearVN, **as of 2026-11-30**, always to be rechecked:

| Item | Rough band (VND) | Notes |
|------|------------------|-------|
| RTX 5060 Ti 16 GB | 14–21 million | Meets VRAM; below the official Isaac Sim GPU class |
| RTX 4080 Super (if still listed) | 32–35 million | Close to the named minimum GPU; stock moves quickly |
| 32 GB DDR5 | 3–8 million | Isaac Sim’s RAM floor is 32 GB, not 16 GB |
| 2 TB SSD | 3–10 million | The “Good” column starts at 500 GB; 2 TB is more comfortable for datasets |
| 850 W PSU | 2.3–4 million | Size the supply to the card you actually buy |

A prebuilt tower with an RTX 5070 Ti was listed around 79 million, but that configuration shipped with 16 GB of RAM: you would still need to raise it to at least 32 GB for Isaac Sim. Those figures exclude tax, differing warranties, and used markets.

OS: Ubuntu 24.04 is the more durable Linux choice (22.04 is on the way out); Windows 11 is also in the support table. macOS does not run Isaac Sim.

### 4. Full tier — the “Good” column: RTX 5080

If you will author Isaac Sim scenes often, use RTX rendering, or train with cameras, aim at the **Good** column: an RTX 5080, 64 GB of RAM if you can, and a large SSD. A standalone RTX 5080 was listed on GearVN at about **39–46 million VND** (2026-11-30, list prices, a range only). Add a CPU, board, 32–64 GB of RAM, an SSD, and a PSU; a complete machine costs substantially more. An RTX 5090 (cards listed around 104–130 million) is more than this course needs as a starting point.

## Hardware step: one cycloidal actuator, not a whole humanoid

If your path is an open-source humanoid (for example Berkeley Humanoid Lite in lessons 06-03 and 10-05), **do not** print and assemble a 16 kg robot first. A better first step is **one** 3D-printed cycloidal actuator (6512 class) on a bench: supply, driver, encoder, angle and torque and backlash measurements, with a hardware power switch in reach.

The public 6512 actuator BOM (motor, driver, bearings, filament) is about **USD 190** at U.S. prices in the project docs; in Vietnam you must add shipping and equivalent local parts. Follow the [hardware documentation](https://berkeley-humanoid-lite.gitbook.io/docs) and the check in lesson 06-03. Remember: printed gearboxes wear; the v1.1.0 notes already point V2 toward off-the-shelf actuators.

## First experiments (pick one)

1. **No NVIDIA GPU:** download one SimReady package, read the license, open the USD in `usdview` or Blender, and write down which profile features (joints, mass, collision) the package actually contains.
2. **MuJoCo / sim-to-sim:** run a Berkeley Humanoid Lite policy check on the machine you have, against the lesson 10-05 checklist.
3. **A Turing-or-newer GPU (including an hourly rental):** install Isaac Lab (headless Newton), open a small env (Cartpole, or a locomotion env) and read the observation and action spaces. You do not need to train to convergence.
4. **A machine that meets the Isaac Sim floor:** in [SimReady Central](https://huggingface.co/spaces/nvidia/simready-central) find a UR arm and a Robotiq gripper, then follow the [pick-and-place walkthrough](https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place) (UR17G + Robotiq 2F-140 + a beverage can) in Isaac Sim. Test joints, a small motion, and contact before you run the full grasp cycle.
5. **Actuator bench:** print and assemble one cycloidal gearbox, run it under a light load, and record backlash; do not jump to a full leg or torso.

Generating props with the NVIDIA AI Blueprint for 3D object generation is optional later work: a `.glb` mesh is **not** yet SimReady (see the course reference page).

## Safety

Actuator motor drives and LiPo packs are not toys. Keep a hardware power switch in reach, as in Chapters 00 and 10. Vent a 3D printer. On a cloud host, stop the instance when you are done.

## Exercises

1. Write one sentence: which path (1–4) matches the machine you have, and which first experiment you will run. If you do not have the hardware, path 1 or 2 is a valid answer.
2. Does Isaac Sim run on an A100? Why? Guidance: it is not supported; those GPUs have no RT Cores.
3. A PC with an RTX 5060 Ti 16 GB and 16 GB of RAM is missing what, relative to the Isaac Sim minimum table?
4. Give one reason to bench a single actuator before you build a whole humanoid.

### Answer guidance

1. The sentence names one path and one experiment; “do all of them” is not done. 2. No; A100/H100 have no RT Cores, and the Isaac Sim docs say they are not supported. 3. The named RTX 4080 GPU class, and the 32 GB RAM floor. 4. You prove the gearbox, backlash, and wiring before multiplying them across many joints; printed cycloidal boxes also wear and are weaker than metal.

## Further reading

- [Isaac Sim requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- [Isaac Lab installation](https://docs.nvidia.com/isaaclab/isaac-lab/installation)
- [SimReady Central on Hugging Face](https://huggingface.co/spaces/nvidia/simready-central) and the [docs](https://docs.omniverse.nvidia.com/simready/latest/simready-central.html)
- [Pick-and-place with SimReady assets](https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place)
- [Berkeley Humanoid Lite](https://lite.berkeley-humanoid.org/) — hardware docs and sim2sim
- The course reference page (SimReady Central and the 3D object-generation blueprint)
