#!/usr/bin/env python3
# coding=utf-8

import rospy
from sensor_msgs.msg import LaserScan


def Lidar_Callback(LaserScan):
    Mid_distance = LaserScan.ranges[180]
    print("dis: ", Mid_distance)


if __name__ == "__main__":
    rospy.init_node("lidar_node")
    rospy.loginfo("Initied lidar successfully")

    Sub = rospy.Subscriber("scan", LaserScan, Lidar_Callback, queue_size=10)
  
    rospy.spin()
    
