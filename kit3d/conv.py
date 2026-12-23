import cv2,sys,os
b=sys.argv[1]
for l in 'rfem':
    i=cv2.imread(f'{b}_{l}.ppm');cv2.imwrite(f'{b}_{l}.png',i,[16,1]);os.remove(f'{b}_{l}.ppm')
i=cv2.imread(f'{b}_k.ppm');cv2.imwrite(f'{b}_k.png',i,[16,1]);os.remove(f'{b}_k.ppm')
