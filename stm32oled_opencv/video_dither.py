import cv2

print(cv2.__version__)


def bit2num(pixcels):
    output_val = 0
    for i, pix in enumerate(pixcels):
        if pix > 128:  # 白色
            output_val += pow(2, i)
    return output_val


def change(gray_avg, img):
    step = 51  # int(255/(2*2+1))
    gray_scale = int(gray_avg / step)

    if gray_scale == 0:
        img[0][0] = 0
        img[0][1] = 0
        img[1][0] = 0
        img[1][1] = 0
    elif gray_scale == 1:
        img[0][0] = 0
        img[0][1] = 0
        img[1][0] = 255
        img[1][1] = 0
    elif gray_scale == 2:
        img[0][0] = 0
        img[0][1] = 255
        img[1][0] = 255
        img[1][1] = 0
    elif gray_scale == 3:
        img[0][0] = 0
        img[0][1] = 255
        img[1][0] = 255
        img[1][1] = 255
    else:
        img[0][0] = 255
        img[0][1] = 255
        img[1][0] = 255
        img[1][1] = 255


def main():
    video_path = r'E:\\_恒星不见\\9月3日.mp4'
    cap = cv2.VideoCapture(video_path)
    fout = open('E:\\02python\\opencv\\stm32oled_opencv\\lin1.txt', 'w')
    while True:
        ret, frame = cap.read()  # 读取一帧图像数据
        if not ret:
            print('end')
            break

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = cv2.resize(frame, (128, 64))

        # 转换为5阶灰度
        k_size = 2
        for h in range(0, 64, k_size):
            for w in range(0, 128, k_size):
                gray_avg = int(
                    sum([
                        frame[h][w], frame[h][w + 1], frame[h + 1][w],
                        frame[h + 1][w + 1]
                    ]) / (k_size * k_size))  # 计算2x2矩阵中灰度平均值
                temp = frame[h:h + 2, w:w + 2]  # 取样
                change(gray_avg, temp)  # 将取样的矩阵根据其灰度值进行处理

        # 转换成ssd1306显示的格式
        convert_val = []
        for row in range(0, 8):
            for col in range(0, 128):
                cur_data = frame[row * 8:row * 8 + 8, col]
                convert_val.append(str(bit2num(cur_data)))

        fout.write("%s\n" % (','.join(convert_val)))
        # cv2.imshow("capture", frame)  #显示
        # if cv2.waitKey(30) & 0xff == ord('q'): #按q退出
        #     break
    fout.close()


main()
