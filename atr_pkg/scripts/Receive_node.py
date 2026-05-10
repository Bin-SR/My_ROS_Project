#!/usr/bin/env python3
#coding=utf-8

import rospy
from std_msgs.msg import String, Int16

def Wave_callback(msg):
    rospy.loginfo(msg.data)

def Wave_s_callback(msg):
    rospy.loginfo(msg.data)


if __name__ == "__main__":
    rospy.init_node("Receive_node")
    rospy.logwarn("Initied Receive_node succeed")

    # 注意这里回调函数作为rospy.Subscriber的参数，不需要输入参数，即只需要函数名
    Sub = rospy.Subscriber("My_Topic", Int16, Wave_callback, queue_size=10)
    Sub2 = rospy.Subscriber("My_s_Topic", String, Wave_s_callback, queue_size=10)

    # while not rospy.is_shutdown(): 不需要
    # spin有隐式循环
    rospy.spin()

