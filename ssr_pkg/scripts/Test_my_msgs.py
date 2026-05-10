#!/usr/bin/env python3

import rospy
from my_msgs.msg import Test

if __name__ == "__main__":
    rospy.init_node("Test_my_msgs")
    pub = rospy.Publisher("Test_Topic", Test, queue_size=20)

    msg = Test()
    msg.grade = "Py-Top"
    msg.star = -12
    msg.data = "Py-data"

    Rate = rospy.Rate(1)

    while not rospy.is_shutdown():
        rospy.loginfo("Pub")
        pub.publish(msg)
        Rate.sleep()