import serial
from time import sleep


def main():
    com = serial.Serial('com3', 460800, timeout=10)
    print(com)
    print(com.isOpen())
    while 1:
        com.write(110)
        sleep(0.1)

main()
