gcc -O3 -march=native -ffast-math -o ${1:-rend} main.c -lm -lpthread 2>&1 | grep -E "error|implicit" | head -20
