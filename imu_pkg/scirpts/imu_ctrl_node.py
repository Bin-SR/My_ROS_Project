#!/usr/bin/env python3
#coding=utf-8
import math
import rospy
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Twist
from tf.transformations import euler_from_quaternion


vel_Pub = rospy.Publisher("cmd_vel", Twist, queue_size=10)

def Cal_PID(Kp, Ki, Kd, Input, Tar):
    Err0 = 0
    Err1 = Err0
    Err0 = Tar - Input
    
    Output = Kp * Err0 + Ki * (Err0 + Err1) + Kd * (Err0 - Err1)

    return Output
 
def IMU_Callback(Imu):

    vel_msg = Twist()
    if Imu.orientation_covariance[0] < 0:
        return
    quaternion = [Imu.orientation.x, Imu.orientation.y, Imu.orientation.z, Imu.orientation.w]
    (Roll, Pitch, Yaw) = euler_from_quaternion(quaternion)

    Roll = Roll * 180 / math.pi
    Pitch = Pitch * 180 / math.pi
    Yaw = Yaw * 180 / math.pi

    rospy.loginfo("roll=%.0f  pitch=%.0f  yaw=%.0f", Roll, Pitch, Yaw)


    vel_msg.angular.z = Cal_PID(0.5, 0, 0.5, Yaw, 0)
    rospy.loginfo("z=%f", vel_msg.angular.z)

    vel_Pub.publish(vel_msg)


    
    
if __name__ == "__main__":

    rospy.init_node("imu_node")
    sub = rospy.Subscriber("/imu/data", Imu, IMU_Callback, queue_size=10)
    rospy.spin()
