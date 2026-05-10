#!/usr/bin/env python3
#coding=utf-8



import rospy
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist
from enum import Enum

class State(Enum):
    FORWARD = 1
    BACKWARD = 2

Current_State = State.FORWARD

Pub = rospy.Publisher("cmd_vel", Twist, queue_size=10)

def Lidar_Callback(LaserScan):
    global Current_State
    Vel_msgs = Twist()
    Mid_distance = LaserScan.ranges[180]
    rospy.loginfo("distance=%f", Mid_distance)

    if Mid_distance <= 1:
        Current_State = State.BACKWARD
    if Mid_distance >= 4:
        Current_State = State.FORWARD

    if Current_State == State.BACKWARD:
        Vel_msgs.linear.x = -0.2
    if Current_State == State.FORWARD:
        Vel_msgs.linear.x = 0.2

    Pub.publish(Vel_msgs)

if __name__ == "__main__":
    rospy.init_node("lidar_escape")

    Sub = rospy.Subscriber("scan", LaserScan, Lidar_Callback, queue_size=10)
    rospy.spin()