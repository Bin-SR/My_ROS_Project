#!/usr/bin/env python3
#coding=utf8
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
# PoseStamped 由Pose和Header组成，Pose中包含Point(xyz坐标)和Quaternio(四元数)
from moveit_msgs.srv import GetPositionIK
from moveit_msgs.msg import Constraints

class MoveArm(Node):
    def __init__(self):
        super(MoveArm, self).__init__('move_test')
        self.cli = self.create_client(GetPositionIK, '/compute_ik')

        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("wait service")

        self.send_request()

    def send_request(self):
        req = GetPositionIK.Request()
        req.ik_request.group_name = 'panda_arm'
        req.ik_request.pose_stamped.header.frame_id = 'panda_link0'

        pose = PoseStamped()
        pose.header.frame_id = 'panda_link0'
        pose.pose.position.x = 1.0
        pose.pose.position.y = 0.0
        pose.pose.position.z = 1.0

        pose.pose.orientation.w = 1.0

        req.ik_request.pose_stamped = pose

        future = self.cli.call_async(req)
        self.get_logger().info("开始规划...")
        rclpy.spin_until_future_complete(self, future)

        result = future.result()

        print(result)

def main(args=None):
    rclpy.init(args=args)
    node = MoveArm()

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()