#!/bin/bash
# compile the 3D renderer and the light mixer (run once per machine)
cd "$(dirname "$0")"; gcc -O3 -march=native -ffast-math -o rend main.c -lm -lpthread && gcc -O3 -march=native -ffast-math -shared -fPIC -o libcomp.so comp.c -lm && echo built
python3 -c "import cv2,numpy,scipy,cairocffi" || pip install --break-system-packages opencv-python-headless numpy scipy cairocffi
fc-list | grep -qi anton || echo "missing font: Anton (Google Fonts)"; fc-list | grep -qi poppins || echo "missing font: Poppins (Google Fonts)"
