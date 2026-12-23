<div align="center">
  <h1>OCR Service</h1>
  <p align="center">
  </p>
  <p>ROS2 Package for OCR Service</p>

  <a href="https://ubuntu.com/download/qualcomm-iot" target="_blank"><img src="https://img.shields.io/badge/Qualcomm%20Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Qualcomm Ubuntu"></a>
  <a href="https://docs.ros.org/en/jazzy/" target="_blank"><img src="https://img.shields.io/badge/ROS%20Jazzy-1c428a?style=for-the-badge&logo=ros&logoColor=white" alt="Jazzy"></a>
  <a href="https://docs.ros.org/en/lyrical/" target="_blank"><img src="https://img.shields.io/badge/ROS%20Lyrical-1c428a?style=for-the-badge&logo=ros&logoColor=white" alt="Lyrical"></a>

</div>

> [!NOTE]
> Supported ROS 2 distributions: Jazzy (Ubuntu 24.04) and Lyrical (Ubuntu 26.04). Commands below use
> `<ros_distro>` as a placeholder: replace it with `jazzy` or `lyrical`.

---
## 👋 Overview

[OCR Service](https://github.com/qualcomm-qrb-ros/ocr_service) is a Project provide ROS2 package written by python for OCR(Optical Character Recognition). It contains:

* Standard ROS Node support Image topic input & Text topic output.
* User guide covers:
  - Service definitions, inputs, and outputs  
  - Installing the Debian package & dependencies via Ubuntu PPA  
  - Running project executables  
  - Building the project from source  

<div align="center">
  <img src="./docs/assets/architecture.png" alt="architecture">
</div>

<br>

`ocr_service` subscribe image topic input & output text topic output.

## 🔎 Table of contents
  * [Supported targets](#-supported-targets)
  * [APIs](#-apis)
  * [Installation](#-installation)
  * [Usage](#-usage)
  * [Build from source](#-build-from-source)
  * [Contributing](#-contributing)
  * [Contributors](#%EF%B8%8F-contributors)
  * [License](#-license)
## 🎯 Supported targets

<table >
  <tr>
    <th>Development Hardware</th>
    <td>Qualcomm Dragonwing™ IQ-9075 EVK</td>
  </tr>
  <tr>
    <th>Hardware Overview</th>
    <th><a href="https://www.qualcomm.com/products/internet-of-things/industrial-processors/iq9-series/iq-9075"><img src="https://s7d1.scene7.com/is/image/dmqualcommprod/dragonwing-IQ-9075-EVK?$QC_Responsive$&fmt=png-alpha" width="160"></a></th>
  </tr>
</table>
---

## 🎯 APIs
### Client

| input                                 | output                                                        |
| ------------------------------------- | ------------------------------------------------------------- |
| Topic name : image topic name(String) | Topic name : OCR result (String) <br>OCR request status: Bool |

### Server and Process Node：

| Input                     | Output                 |
| ------------------------- | ---------------------- |
| Topic : sensor_msgs/Image | Topic : Std_msg/String |

### Test Node:

| Input                     | Output                                              |
| ------------------------- | --------------------------------------------------- |
| String : image topic name <br> String : picture path |  Topic : sensor_msgs/Image |
## Service msg

### ocr_service::ocr_msg::OcrRequest

```
string image_topic_name
---
string ocr_topic_name
bool success
```
---

## ✨ Installation

### Add Qualcomm IoT PPA for Ubuntu

```bash
sudo add-apt-repository ppa:ubuntu-qcom-iot/qcom-ppa
sudo add-apt-repository ppa:ubuntu-qcom-iot/qirp
sudo apt update
```

### Install Debian Package

```bash
sudo apt install ros-<ros_distro>-ocr-service
```

### Install OCR Dependencies

```bash
sudo apt install tesseract-ocr
pip3 install pytesseract
```

> [!NOTE]
> `pytesseract` is not available as a Debian package. If `pip3` reports an
> `externally-managed-environment` error, install it into a virtual environment
> created with `--system-site-packages` so the ROS Python packages stay visible.
---
## 🚀 Usage

```bash
# Terminal 1: launch ocr_server
export HOME=/home
source /opt/ros/<ros_distro>/setup.bash
ros2 run ocr_service ocr_server
```

The OCR server can subscribe to multiple image topics at the same time. Each
requested image topic creates an independent OCR output topic named
`<image_topic>_ocr`. Idle OCR topics are removed automatically when no image
input is seen for `topic_idle_timeout_sec` seconds.

```bash
# Optional: tune OCR concurrency and idle cleanup
ros2 run ocr_service ocr_server --ros-args \
  -p max_concurrent_ocr:=2 \
  -p topic_idle_timeout_sec:=30.0 \
  -p cleanup_period_sec:=5.0 \
  -p drop_frames_when_busy:=true
```

```bash
# Terminal 2: launch ocr_testnode
export HOME=/home
source /opt/ros/<ros_distro>/setup.sh
ros2 run ocr_service ocr_testnode --topic <image_topic> --picture <image_path>
```

```bash
# Terminal 3: launch ocr_client
export HOME=/home
source /opt/ros/<ros_distro>/setup.sh
ros2 run ocr_service ocr_client <image_topic>
```

The client response contains the OCR result topic for that image topic. For
example, requesting `/camera/front/image_raw` returns
`/camera/front/image_raw_ocr`.

---

## 🧱 Build From Source

### Dependencies

```bash
sudo apt install debhelper dh-python python3-all python3-setuptools python3-pytest \
  tesseract-ocr ros-<ros_distro>-example-interfaces ros-<ros_distro>-cv-bridge \
  ros-<ros_distro>-ament-cmake ros-<ros_distro>-rosidl-default-generators \
  ros-<ros_distro>-rosidl-default-runtime ros-<ros_distro>-std-msgs
```

### Build OCR_Service

Build and install the Debian packages, `ocr_msg` first:

```bash
git clone https://github.com/qualcomm-qrb-ros/ocr_service.git
cd ocr_service/ocr_msg && dpkg-buildpackage -us -uc -b
sudo dpkg -i ../ros-<ros_distro>-ocr-msg_*.deb
cd ../ocr_ros2node && dpkg-buildpackage -us -uc -b
sudo dpkg -i ../ros-<ros_distro>-ocr-service_*.deb
```

The `debian/` directories target Lyrical (Ubuntu 26.04) on `main`. For Jazzy, use the `jazzy` branch.

---

## 🤝 Contributing

We love community contributions! Get started by reading our [CONTRIBUTING.md](CONTRIBUTING.md).<br>
Feel free to create an issue for bug report, feature requests or any discussion💡.

## ❤️ Contributors

Thanks to all our contributors who have helped make this project better!

<table>
  <tr>
    <td align="center"><a href="https://github.com/whisper-chen"><img src="https://avatars.githubusercontent.com/u/131732949?v=4&size=64" width="100" height="100" alt="quic-zhanlin"/><br /><sub><b>Whisper-chen</b></sub></a></td>
  </tr>
</table>

## 📄 License

This project is licensed under the **BSD 3-Clause-Clear (“New” or “Revised”) License**.