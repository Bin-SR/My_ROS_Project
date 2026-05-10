#!/usr/bin/env python3
#coding=utf-8
import math
import rospy
from sensor_msgs.msg import Imu
from tf.transformations import euler_from_quaternion


def IMU_Callback(Imu):
    if Imu.orientation_covariance[0] < 0:
        return
    quaternion = [Imu.orientation.x, Imu.orientation.y, Imu.orientation.z, Imu.orientation.w]
    (Roll, Pitch, Yaw) = euler_from_quaternion(quaternion)

    Roll = Roll * 180 / math.pi
    Pitch = Pitch * 180 / math.pi
    Yaw = Yaw * 180 / math.pi

    rospy.loginfo("roll=%.3f  pitch=%.3f  yaw=%.3f", Roll, Pitch, Yaw)
    
    
if __name__ == "__main__":

    rospy.init_node("imu_node")
    sub = rospy.Subscriber("/imu/data", Imu, IMU_Callback, queue_size=10)

    rospy.spin()
