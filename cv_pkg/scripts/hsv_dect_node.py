#!/usr/bin/env python3

import cv2
import rospy
from cv_bridge import CvBridge, CvBridgeError  # 把ROS中Image消息包格式转换为OpenCV，以及转换出错的Error
from sensor_msgs.msg import Image

h_min = 10
h_max = 40
s_min = 90
s_max = 255
v_min = 1
v_max = 255

def Cam_RGB_Callback(Image_msg):
    global h_min, h_max, s_max, s_min, v_max, v_min
    tar_y = 0
    tar_x = 0
    tar_count = 0
    # 实例化对象 CvBridge
    bridge = CvBridge()

    # 尝试转换
    try:
        cv_image = bridge.imgmsg_to_cv2(Image_msg, "bgr8")
    except CvBridgeError as e:
        rospy.logerr("Error convert: %s", e)
        return
    
    hsv_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.split(hsv_image)
    v = cv2.equalizeHist(v)
    hsv_image = cv2.merge([h, s, v])

    th_image = cv2.inRange(hsv_image, (h_min, s_min, v_min), (h_max, s_max, v_max))

    # 开操作 (去除一些噪点)
    element = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    th_image = cv2.morphologyEx(th_image, cv2.MORPH_OPEN, element)

    # 闭操作 (连接一些连通域)
    th_image = cv2.morphologyEx(th_image, cv2.MORPH_CLOSE, element)

    height, width = cv_image.shape[:2]
    for y in range(height):
        for x in range(width):
            if th_image[y, x] == 255:
                tar_x += x
                tar_y += y
                tar_count += 1
    if tar_count:
        cen_x = tar_x // tar_count
        cen_y = tar_y // tar_count
        rospy.loginfo("central axi:%d, %d, tar_count=%d", cen_x, cen_y, tar_count)
        cv2.line(cv_image, (cen_x - 10, cen_y), (cen_x + 10, cen_y), (255, 0, 0), 2)
        cv2.line(cv_image, (cen_x, cen_y - 10), (cen_x, cen_y + 10), (255, 0, 0), 2)
    else:
        rospy.logwarn("Target disappear!!")

    cv2.imshow("RGB", cv_image)
    cv2.imshow("HSV", hsv_image)
    cv2.imshow("Result", th_image)
    cv2.waitKey(5)

def nothing(x):
    pass


if __name__ == "__main__":
    rospy.init_node("hsv_image")
    sub = rospy.Subscriber("/kinect2/qhd/image_color_rect", Image, Cam_RGB_Callback, queue_size=1)

    # 创建一个窗口，用于调节阈值
    cv2.namedWindow("Threshold")
    # 在该窗口中创建滑杆
    # "hue_min"为滑杆名称
    # "Threshold"为窗口名
    # hue_min为目标控制变量
    # 179是0到179数值
    # nothing为回调函数，这里不需要
    cv2.createTrackbar("hue_min", "Threshold", h_min, 179, nothing)
    cv2.createTrackbar("hue_max", "Threshold", h_max, 179, nothing)
    cv2.createTrackbar("sat_min", "Threshold", s_min, 255, nothing)
    cv2.createTrackbar("sat_max", "Threshold", s_max, 255, nothing)
    cv2.createTrackbar("val_min", "Threshold", v_min, 255, nothing)
    cv2.createTrackbar("val_max", "Threshold", v_max, 255, nothing)

    # 创建3个窗口
    cv2.namedWindow("RGB")
    cv2.namedWindow("HSV")
    cv2.namedWindow("Result")

    loop_rate = rospy.Rate(30)

    while not rospy.is_shutdown():
        h_min = cv2.getTrackbarPos("hue_min", "Threshold")
        h_max = cv2.getTrackbarPos("hue_max", "Threshold")
        s_min = cv2.getTrackbarPos("sat_min", "Threshold")
        s_max = cv2.getTrackbarPos("sat_max", "Threshold")
        v_min = cv2.getTrackbarPos("val_min", "Threshold")
        v_max = cv2.getTrackbarPos("val_max", "Threshold")

        loop_rate.sleep()
        # rospy.spin()
    
    cv2.destroyAllWindows()
