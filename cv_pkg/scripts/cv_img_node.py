#!/usr/bin/env python3

import cv2
import rospy
from cv_bridge import CvBridge, CvBridgeError  # 把ROS中Image消息包格式转换为OpenCV，以及转换出错的Error
from sensor_msgs.msg import Image


def Cam_RGB_Callback(Image_msg):
    # 实例化对象 CvBridge
    bridge = CvBridge()

    # 尝试转换
    try:
        cv_image = bridge.imgmsg_to_cv2(Image_msg, "bgr8")
    except CvBridgeError as e:
        rospy.logerr("Error convert: %s", e)
        return
    
    cv2.imshow("RGB", cv_image)
    cv2.waitKey(1)

    
if __name__ == "__main__":
    rospy.init_node("cv_img_node")
    sub = rospy.Subscriber("/kinect2/qhd/image_color_rect", Image, Cam_RGB_Callback, queue_size=1)

    rospy.spin()
