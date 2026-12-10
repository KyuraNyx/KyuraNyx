<div align="center">

# Hayqal Husein Alhabsyi (`@KyuraNyx`)

**Computer Engineering Undergraduate · Faculty of Computer Science (FILKOM), Universitas Brawijaya**

*Engineering across the hardware-to-cloud stack — from FPGA RTL, ESP32 Edge AI, and UAV Robotics to Kubernetes infrastructure, real-time data pipelines, and cloud security.*

[![Email](https://img.shields.io/badge/Email-playfulcloud17%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:playfulcloud17@gmail.com)
[![Location](https://img.shields.io/badge/Malang-East%20Java%2C%20Indonesia-0F172A?style=for-the-badge&logo=googlemaps&logoColor=white)](#)
[![Robotics](https://img.shields.io/badge/UAV%20Team-ROBOTIIK%20Quadcopter-1E293B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Robotiik-Quadcopter-Team)

</div>

---

## Core Engineering Domains

| Domain | Focus & Capabilities |
| :--- | :--- |
| **AI, Computer Vision & GPU Compute** | Lightweight object detection & attention architectures (`YOLO26 + DSCA`), Explainable AI (`Grad-CAM`), Native `CUDA C++` & `Numba` parallel computing |
| **IoT, Embedded & Edge Compute** | On-device AI inference & firmware on `ESP32-S3` / `ESP32-C3` (`ESP-WHO`, `MicroPython`, `Arduino C++`), RTL hardware design on `Xilinx Artix-7 FPGA` (`VHDL`) |
| **UAV Robotics** | Member of **[ROBOTIIK Quadcopter Team](https://github.com/Robotiik-Quadcopter-Team)** (FILKOM UB), exploring autonomous aerial robotics, onboard compute, and drone systems |
| **Networking, Servers & Data Infrastructure** | End-to-end Lambda telemetry pipelines (`MQTT`, `Kafka`, `PySpark`, `Airflow`), packet inspection (`Scapy`), and real-time `Grafana` observability |
| **DevOps & Cloud Computing** | Infrastructure as Code (`Terraform`, `Ansible`), High-Availability `K3s` Kubernetes clusters, `HAProxy` / `Nginx`, and cloud architecture across `AWS`, `Azure`, & `GCP` |
| **Cybersecurity & Cryptography** | Cloud Intrusion Detection (`AWS GuardDuty`, `Suricata`), NIST lightweight AEAD cryptography (`ASCON-128`), `TLS`, and network reconnaissance automation |
| **AI Agent Enthusiast** | Exploring autonomous tool-using AI agents, multi-step orchestration workflows, and intelligent system automation |

---

## Featured Projects

### AI, Computer Vision & GPU Computing
| Project | Highlights | Stack |
| :--- | :--- | :--- |
| **[`plant-pathology-yolo26-dsca`](https://github.com/KyuraNyx/plant-pathology-yolo26-dsca)** | 38-class plant leaf disease diagnosis web app & CLI integrating custom Dynamic Spatial-Coordinate Attention (`DSCA`), `Grad-CAM` XAI overlays, and 6-condition robustness stress-testing (up to 99.84% Top-1 accuracy, 1.22 MB edge variant). | `PyTorch` · `YOLO26` · `Grad-CAM` · `Gradio` · `Python` |
| **[`cuda-linear-regression-benchmark`](https://github.com/KyuraNyx/cuda-linear-regression-benchmark)** | GPU-accelerated linear regression benchmark comparing Native `CUDA C++` (`nvcc`, shared-memory binary tree reduction) and `Numba CUDA` against CPU baselines across 1M samples. | `CUDA C++` · `Numba` · `Python` · `Makefile` |

### Edge AI, IoT & Embedded Hardware
| Project | Highlights | Stack |
| :--- | :--- | :--- |
| **[`smart-door-lock`](https://github.com/KyuraNyx/smart-door-lock)** | Zero-cloud biometric smart door lock on `ESP32-S3 CAM` using on-device `ESP-WHO` facial recognition, `SH1106G` OLED UI, keypad PIN fallback, `MC-38` reed switch anti-collision logic, local MJPEG stream, and `TLS` Telegram photo alerts. | `ESP32-S3` · `ESP-WHO` · `C++` · `TLS` · `I2C/DVP` |
| **[`secure-motion-logger-ascon128`](https://github.com/KyuraNyx/secure-motion-logger-ascon128)** | End-to-end encrypted IoT motion telemetry node (`ESP32-S3` + `MPU-6050`) performing on-chip **ASCON-128** AEAD encryption in `MicroPython` over `HiveMQ MQTT` to a `Kali Linux` gateway & `Looker Studio`. | `ESP32-S3` · `MicroPython` · `ASCON-128` · `MQTT` |
| **[`fpga-digital-clock-alarm-basys3`](https://github.com/KyuraNyx/fpga-digital-clock-alarm-basys3)** | Pure RTL digital clock and piezo melody alarm synthesizer implemented on `Digilent Basys 3` (`Xilinx Artix-7 FPGA`) with 100 MHz clock dividers, 7-segment multiplexing, and hierarchical FSMs. | `VHDL` · `Artix-7 FPGA` · `RTL` · `Basys 3` |
| **[`smart-desk-clock`](https://github.com/KyuraNyx/smart-desk-clock)** | `ESP32-C3 Mini` environmental & time monitor combining `DHT11`, `MQ-135` air quality sensing, `WiFiManager` captive portal, `NTP` sync, and an animated `RoboEyes` OLED UI. | `ESP32-C3` · `Arduino C++` · `OLED` · `IoT` |

### Cloud, DevOps & Data Center Infrastructure
| Project | Highlights | Stack |
| :--- | :--- | :--- |
| **[`k3s-ha-webserver-aws`](https://github.com/KyuraNyx/k3s-ha-webserver-aws)** | Zero-touch 4-node `AWS EC2` High-Availability Kubernetes cluster provisioned with `Terraform` and configured via 6-play `Ansible` automation (`LVM`, `K3s`, `Nginx` replicas, `HAProxy` load balancer). | `Terraform` · `Ansible` · `K3s` · `AWS` · `HAProxy` |
| **[`realtime-datacenter-data-platform`](https://github.com/KyuraNyx/realtime-datacenter-data-platform)** | End-to-end Lambda-architecture telemetry platform for a 22-device server room featuring real-time ASHRAE hotspot & PUE streaming, raw archival, star-schema warehousing, and observability dashboards. | `Kafka` · `PySpark` · `Airflow` · `PostgreSQL` · `MongoDB` · `Grafana` · `Docker` |

### Cybersecurity & Network Defense
| Project | Highlights | Stack |
| :--- | :--- | :--- |
| **[`Cloud-IDS-AWS-GuardDuty`](https://github.com/KyuraNyx/Cloud-IDS-AWS-GuardDuty)** | Dual-layer Defense-in-Depth Intrusion Detection System on `AWS` combining `Amazon GuardDuty`, host-based `Suricata` DPI, `EventBridge` / `SNS` alerting, and `CloudWatch` → `Grafana` monitoring. | `AWS GuardDuty` · `Suricata` · `CloudWatch` · `Grafana` · `Shell` |
| **[`portfolio-cyber-projects`](https://github.com/KyuraNyx/portfolio-cyber-projects)** | Applied network security & cryptography toolkit featuring a `Scapy` packet sniffer, network port scanner, `Nmap` automation scripts, hash cracker, and cipher implementations. | `Python` · `Scapy` · `Nmap` · `Bash` |

---

## Tech Stack & Toolbox

**Languages & HDL**
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2FC%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA%20C%2B%2B-76B900?style=flat-square&logo=nvidia&logoColor=white)
![VHDL](https://img.shields.io/badge/VHDL%20(RTL)-543729?style=flat-square&logo=xilinx&logoColor=white)
![HCL](https://img.shields.io/badge/Terraform%20HCL-844FBA?style=flat-square&logo=terraform&logoColor=white)
![Bash](https://img.shields.io/badge/Bash%20%2F%20Shell-121011?style=flat-square&logo=gnubash&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)

**AI, Computer Vision & Data**
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO-00FFFF?style=flat-square&logo=yolo&logoColor=black)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white)
![Apache Spark](https://img.shields.io/badge/PySpark-E25A1C?style=flat-square&logo=apachespark&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white)

**Cloud, DevOps & Infrastructure**
![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Microsoft Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![Google Cloud](https://img.shields.io/badge/GCP-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![Kubernetes](https://img.shields.io/badge/K3s%20%2F%20K8s-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat-square&logo=ansible&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)

**Embedded, IoT & Cybersecurity**
![Espressif](https://img.shields.io/badge/ESP32--S3%20%2F%20C3-E7352C?style=flat-square&logo=espressif&logoColor=white)
![MicroPython](https://img.shields.io/badge/MicroPython-2B2728?style=flat-square&logo=micropython&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00878F?style=flat-square&logo=arduino&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=eclipse-mosquitto&logoColor=white)
![Kali Linux](https://img.shields.io/badge/Kali%20Linux-557C94?style=flat-square&logo=kalilinux&logoColor=white)
![Suricata](https://img.shields.io/badge/Suricata%20IDS-DC143C?style=flat-square&logo=security&logoColor=white)

---

<div align="center">

*Open to collaborations & engineering opportunities in **AI/CV**, **AI Agents**, **Edge & Embedded Systems**, **Cloud/DevOps**, **Cybersecurity**, and **UAV Robotics**.*

</div>
