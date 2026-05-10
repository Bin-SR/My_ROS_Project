#!/usr/bin/env python3

import rospy
from nav_msgs.msg import OccupancyGrid

if __name__ == "__main__":
    rospy.init_node("map_pub_node")
    map_pub = rospy.Publisher("/map", OccupancyGrid, queue_size=10)
    loop_rate = rospy.Rate(1)

    map = OccupancyGrid()
    map.header.frame_id = "map"
    map.header.stamp = rospy.Time.now()

    map.info.origin.position.x = 1.0
    map.info.origin.position.y = 1.0
    map.info.resolution = 1.0
    map.info.width = 4
    map.info.height = 2

    map.data = [0] * 2 * 4
    # map.data.reshape(4, 2)
    map.data = (100, 100, 0, -1, 0, 0, 0, 0)
    while not rospy.is_shutdown():
        rospy.loginfo("py_pub")
        map_pub.publish(map)
        loop_rate.sleep()



