#!/usr/bin/env python3

import rospy
from my_msgs.msg import Test


def my_msgs_Callback(msg):
    rospy.loginfo(msg.grade)
    rospy.loginfo(msg.star)
    rospy.loginfo(msg.data)


if __name__ == "__main__":
    rospy.init_node("Receive_my_msgs")
    rospy.loginfo("Initied succeed!")
    sub = rospy.Subscriber("Test_Topic", Test, my_msgs_Callback, queue_size=10)

    rospy.spin()
