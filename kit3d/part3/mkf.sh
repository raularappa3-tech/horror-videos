gcc -O3 -march=native -ffast-math -fprofile-generate -fprofile-update=single -o rnp main.c -lm -lpthread 2>/dev/null
mkdir -p tst; for j in "zp1 .5" "zp5 .6" "zp10 .6" "zp13 .8" "zp15 .6" "zp16 .5" "zg7 .5" "zp19 .7" "zp11 .5" "zp23 .5";do set -- $j;./rnp $1 tst/G 180 320 $2 1 0;done
gcc -O3 -march=native -ffast-math -fprofile-use -fprofile-correction -Wno-missing-profile -o rnp main.c -lm -lpthread 2>/dev/null
