---
permalink: /
title: "About me"
excerpt: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

## Personal Information

Aloha! I am currently a Ph.D Candidate in [the Intelligent Positioning and Navigation Lab (IPNL)](https://www.polyu.edu.hk/aae/ipn-lab/us/index.html), The Hong Kong Polytechnic University, advised by **Dr. Li-Ta Hsu** and **Dr. Weisong Wen**. I was also a visiting student in [the ARCO Lab](https://arcolab.mcmaster.ca/?page_id=25) at McMaster University, advised by **Dr. Matthew Giamou**. I received my master's and bachelor's degrees from [the GREAT Lab](https://igmas.sgg.pub:8006/home), Wuhan University, advised by **Dr. Xingxing Li**.

**Education:**
- Ph.D. in Navigation and Positioning, The Hong Kong Polytechnic University (2023-present, in writing phase)
- M.Sc. in Engineering, Wuhan University (2020-2023) - Guidance, Navigation and Control
- B.C.s in Engineering, Wuhan University (2016-2020) - Navigation Engineering

---

## Research Interests

My research interests focus on three interconnected areas:

1. **Robust Navigation:** Address robust navigation problems with complementary sensors (GNSS/IMU/Odometer/Camera/LiDAR/RADAR) through tightly-coupled fusion techniques.

2. **Trust-worthy Optimization:** Design certifiably optimal, efficient, and robust estimators. The techniques employed include Kalman filtering, factor graph optimization (FGO), convex optimization, and deep learning.

3. **Certifiable Navigation:** Relax FGO into convex problems and provide globally optimal certificates for navigation tasks including localization, mapping, planning, and control.

---


## Videos & Tutorials

Explore my **[5-Minute Tutorials](/videos/#tutorials)** on state estimation, mapping, and robot navigation, alongside **[research talks](/videos/#talks)** and **[project demonstrations](/videos/#demos)**.

{% assign tutorials = site.data.videos | where: "category", "tutorials" %}
{% assign latest_tutorial = tutorials | first %}
{% if latest_tutorial %}
**Latest episode ({{ tutorials.size }}):** [{{ latest_tutorial.title }}](https://www.youtube.com/watch?v={{ latest_tutorial.id }})

{{ latest_tutorial.description }}{% if latest_tutorial.colab %} [Try the examples in Colab]({{ latest_tutorial.colab }}).{% endif %}
{% endif %}

{% assign recent_talk = site.data.videos | where: "category", "talks" | first %}
{% if recent_talk %}
**Recent talk:** [{{ recent_talk.title }}](https://www.youtube.com/watch?v={{ recent_talk.id }}){% if recent_talk.context %} · {{ recent_talk.context }}{% endif %}{% if recent_talk.paper %} · [Paper]({{ recent_talk.paper }}){% endif %}
{% endif %}

---

## Selected Awards & Honors

| Year | Award |
|:-----|:------|
| 2020 | Wuhan University Outstanding Undergraduate Graduate |
| 2019 | Wuhan University Research Postgraduate Recommendation (the only one) |
| 2019 | First Prize in Wuhan University Surveying Competition |

---



## Selected News

| Date | News |
|:-----|:-----|
| **Dec 7, 2026** | The *IROS 2026* presentation of our *IEEE RA-L* paper, “Certifiable Alignment of GNSS and Local Frames via Lagrangian Duality,” is now available. [[Video](https://www.youtube.com/watch?v=mDQLUq6VvzA)] [[Paper](https://doi.org/10.1109/LRA.2026.3693943)] |
| **Oct 2026** | Invited talk at *IEEE CSS TCSP Rising Star Symposium* on certifiable state estimation [[Video](https://www.youtube.com/watch?v=fVrW5whgSvk)] |
| **Jun 17, 2026** | Paper accepted at *IEEE T-ITS*: "Online IMU-odometer Calibration using GNSS Measurements for Autonomous Ground Vehicle Localization" [[paper](https://doi.org/10.1109/TITS.2026.3706684)]|
| **Jun 5, 2026** | Spotlight talk at *ICRA Robot Meets Ranging Workshop* [@Vienna, Austria] on "A Decentralized LiDAR-SLAM System with Certifiably Optimal Pose Graph Optimization" [[slide](../files/2026-song-icra-workshop-lidar-slam-slides.pdf)] |
| **Jun 1, 2026** | Paper accepted at *Nature Portfolio journal Wireless Technology*: "Degeneration of Sliding-Window Factor Graph Optimization into Iterated Extended Kalman Filtering" [[paper](https://www.nature.com/articles/s44459-026-00069-4)]|
| **Apr 29, 2026** | Paper accepted at *IEEE RA-L*: "Certifiable Alignment of GNSS and Local Frames via Lagrangian Duality" [[paper](https://ieeexplore.ieee.org/abstract/document/11520682/)]|
| **Jan 1, 2026** | Finished visiting at *McMaster University ARCO Lab*. Special thanks to Dr. Matthew Giamou for the great hosting and mentorship |
| **Nov 10, 2025** | Seminar talk at *McMaster University CAS department* [[video](https://www.youtube.com/watch?v=YbkHmWe-0d0)] |
| **May 1, 2025** | Presented at *IEEE/ION PLANS 2025* [[slide](../files/2025-plans.pdf)] |
| **May 4, 2024** | Presented at *European Navigation Conference 2024* [[slide](../files/2024-enc.pdf)]|

---



## Invited Talks

| Date | Talks |
|:-----|:-----|
| **Oct 2026** | *IEEE CSS TCSP Rising Star Symposium* [[Video](https://www.youtube.com/watch?v=fVrW5whgSvk)] |
| **2025** | *PolyU Workshop* [@Hong Kong SAR, China] [[slide](../files/2025-polyu.pdf)] |
| **2025** | *McMaster University* [@Hamilton, Canada]  [[video](https://www.youtube.com/watch?v=YbkHmWe-0d0)] |

---





## Teaching & Mentoring

**Teaching Assistant:**
- 2025-2026: AAE5303 Robust Control Technology in Low-Altitude Aerial Vehicle (Postgraduate)
  - Teach ORB-SLAM3 coding tutorial and 3D Gaussian Splatting
- 2023-2024: AAE3004 Dynamic Systems and Control (Undergraduate)
  - Design teaching materials and conduct PID control experiments using ROS

**Student Supervision:**
- **M.Sc. Student:** M. H. (PolyU, 2026) - Certifiably optimal semantic LiDAR mapping
- **B.Sc. Student:** Y. T. (WHU, 2021) - PPP/INS/Vision tightly coupled integration navigation

---



## Service

- **Professional Memberships:** 
  - Member, IEEE RAS Technical Committee on Optimization for Robotics
- **Journal Reviewer:** RA-L, NAVIGATION, TITS, TAES, TVT, TIE
- **Conference Reviewer:** RSS, ITSC, IV, NAVICON

---

## Software & Open Source

Explore **[Open Source](/open-source/)** for the KFV–FGO Comparison toolbox, certifiable Doppler alignment and positioning code, and the FieldNav dataset. More projects are available on my **[GitHub profile](https://github.com/Baoshan-Song)**.

---


For more details, please refer to my [CV](../assets/SBS_Curriculum_Vitae.pdf).
