import serial
from time import sleep


def get_bmp_data_v2():
    filepath = 'E:\\02python\\opencv\\stm32oled_opencv\\lin1.txt'

    f = open(filepath)
    bmp_data = []
    for line in f:
        val = line.strip().split(',')
        if len(val) == 0:
            continue
        bmp_data.append([int(x) for x in val])
    f.close()
    return bmp_data


def main():
    com = serial.Serial('com3', 460800, timeout=10)
    print(com)
    print(com.isOpen())

    bmp_data = get_bmp_data_v2()
    print(len(bmp_data))
    for frame in bmp_data:
        com.write(bytes(frame))
        sleep(0.02)

while 1:
    main()
