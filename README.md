# Gas Gauge Project -- EEZ-Studio + LVGL-Micropython
This project is a prototype of an gas gauge using an ESP32-S3, a GC9A01 display.  
Screen graphs are developed in EEZ-Studio.

<img src="docs/images/gauge_hw.jpg" title="gauge hardware">

## Hardware Assumptions 
*  ESP32-S3 module
*  Round TFT Display 240x240  LCD Display SPI DC3.3V
*  wiring and connectors

## Software Assumptions
* Developing on Ubuntu V26.04 (V24.04 may be ok, but untested)
* EEZ-Studio installed: example ~/bin/eez-studio/squashfs-root
* mpremote installed
  
## Basic Install
```
cd ~/micropython_projects
git clone https://github.com/foldedtoad/gas_gauge_eez-studio.git
cd gas_gauge_eez-studio

cd ~/micropython_projects/gas_gauge_eez-studio/firmware/
git clone https://github.com/lvgl-micropython/lvgl_micropython.git
cd ~/micropython_projects/gas_gauge_eez-studio

tools/build_fw.sh   # this takes about 10 minutes to build
tools/deploy_mp.sh
tools/deploy_app.sh

mpremote reset; sleep 2; mpremote run main.py

```
<img src="docs/images/ees-studio.png" title="EEZ-Studio">

