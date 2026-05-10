#!/usr/bin/env python3
# coding=utf-8

import rospy
from geometry_msgs.msg import Twist

if __name__ == "__main__":
    rospy.init_node("vel_cmd")
    rospy.logwarn("Initied Receive_node succeed")

    Pub = rospy.Publisher("cmd_vel", Twist, queue_size=10)
    Rate = rospy.Rate(30)

    vel_msg = Twist()
    vel_msg.angular.z = 0.0

    rospy.loginfo("Send msgs")
    while not rospy.is_shutdown():
        Pub.publish(vel_msg)
        Rate.sleep()

