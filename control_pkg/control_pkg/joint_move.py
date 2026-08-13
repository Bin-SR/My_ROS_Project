#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

from builtin_interfaces.msg import Duration

class JointMover(Node):

    def __init__(self):

        super().__init__('joint_mover')

        self.publisher = self.create_publisher(
            JointTrajectory,
            '/panda_arm_controller/joint_trajectory',
            10
        )

        self.timer = self.create_timer(2.0, self.move_robot)

        self.sent = False

    def move_robot(self):

        if self.sent:
            return

        traj = JointTrajectory()

        traj.joint_names = [
            'panda_joint1',
            'panda_joint2',
            'panda_joint3',
            'panda_joint4',
            'panda_joint5',
            'panda_joint6',
            'panda_joint7'
        ]

        point = JointTrajectoryPoint()

        point.positions = [
            0.0,
            -0.5,
            0.0,
            -2.0,
            0.0,
            1.57,
            0.8
        ]
        # 从轨迹开始，到达这个点需要3秒,控制器自动插值,平滑运动
        point.time_from_start = Duration(sec=3)

        traj.points.append(point)

        self.publisher.publish(traj)

        self.get_logger().info("轨迹已发送")

        self.sent = True


def main(args=None):

    rclpy.init(args=args)

    node = JointMover()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()