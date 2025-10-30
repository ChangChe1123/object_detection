import cv2
import os

# 定义函数读取视频文件中图片并保存
def get_image(video_file, pic_dir):
    if not os.path.exists(pic_dir):
        os.makedirs(pic_dir)
    # 文件编号区分不同文件
    index = 0
    # 获取视频对应物品名称
    pic_names = os.path.basename(video_file)  # 带后缀的文件名
    pic_name = pic_names.split('.')[0]  # 不带后缀的文件名
    # cv2读取视频文件
    vc = cv2.VideoCapture(video_file)
    # 判断载入的视频是否可以打开
    rval = vc.isOpened()
    cnt = 0
    while rval:  # 循环读取视频帧
        rval, frame = vc.read()
        # 每帧保存一张图片
        if rval:
            cv2.imshow("capture", frame)
            cnt += 1
            if cnt >= 20:
                cnt = 0
                index = index + 1
                save_file = pic_dir + pic_name + '_' + str(index).zfill(5) + '.jpg'
                cv2.imwrite(save_file, frame)  # 存储为图像，保存名为文件夹名
            cv2.waitKey(1)
        else:
            break
    vc.release()
    print("已保存%d" % (index - 1) + "张图片")

# 定义视频和图片存放目录
video_path = './video/'
image_path = './images/'

# 获取视频目录下文件列表
video_files = [i for i in os.listdir(video_path) if i.split('.')[-1] in ['mp4']]
#print(video_files)

for file_name in video_files:
    video_file = video_path + file_name
    print(video_file)
    get_image(video_file, image_path)
