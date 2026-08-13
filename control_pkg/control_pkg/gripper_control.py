#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from rclpy.action import ActionClient

from control_msgs.action import GripperCommand


class GripperControl(Node):

    def __init__(self):

        super().__init__('gripper_control')

        self.client = ActionClient(
            self,
            GripperCommand,
            '/panda_hand_controller/gripper_cmd'
        )

        self.client.wait_for_server()

        self.send_goal()

    def send_goal(self):

        goal_msg = GripperCommand.Goal()

        # 夹爪 0.04为开 0.0为闭
        goal_msg.command.position = 0.04

        goal_msg.command.max_effort = 1.0

        self.get_logger().info("发送夹爪指令")

        self.future = self.client.send_goal_async(goal_msg)

        self.future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:

            self.get_logger().info('目标被拒绝')
            return

        self.get_logger().info('目标已接受')

def main(args=None):

    rclpy.init(args=args)

    node = GripperControl()

    rclpy.spin_once(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()