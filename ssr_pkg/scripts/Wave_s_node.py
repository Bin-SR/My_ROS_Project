#!/usr/bin/env python3
#coding=utf-8

import rospy 
from std_msgs.msg import String


if __name__ == "__main__":
    # init 初始化节点，参数为节点名称 name_node
    rospy.init_node("Wave_s_node")
    # 提示节点初始化成功
    rospy.logwarn("Initied Wave_s_node succeed")

    # 定义发布者， 参数一般需要定义三个， name_Topic, data_class, queue_size
    # 话题名称 数据类型 消息队列长度
    Pub = rospy.Publisher("My_s_Topic", String, queue_size=10)

    #定义一个频率 输入参数即频率
    Rate = rospy.Rate(1)

    while not rospy.is_shutdown():
        rospy.loginfo("py:147") # 仅表示进入循环中
        msg = String()
        msg.data = "xyz"
        Pub.publish(msg)

        Rate.sleep() 
