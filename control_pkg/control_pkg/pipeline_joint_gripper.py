#!/usr/bin/env python3

# 该示例实现，手动输入关节角，交由controller执行
# 我们最终的目的是，给定一个目标位置，由moveit通过逆运动学解算每个关节角，自动生成轨迹，实现将机械臂移动到目标位置，并且控制夹爪的开合
# 目标位置可以人为给定，也可以通过传感器获取，如摄像头等

import math
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint   

from rclpy.action import ActionClient   
from control_msgs.action import GripperCommand

from builtin_interfaces.msg import Duration

from tf2_ros import TransformListener, Buffer
import transforms3d.euler as euler

class PipelineJointGripper(Node):
    def __init__(self):
        super().__init__('pipeline_joint_gripper')

        # 关节控制发布器
        self.joint_publisher = self.create_publisher(
            JointTrajectory,
            '/panda_arm_controller/joint_trajectory',
            10
        )

        # 夹爪控制客户端
        self.gripper_client = ActionClient(
            self,
            GripperCommand,
            '/panda_hand_controller/gripper_cmd'
        )

        # tf_buffer和tf_listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.gripper_client.wait_for_server()

        # 定时器，2秒后执行动作
        self.timer = self.create_timer(2.0, self.execute_pipeline)
        self.start = False

    # 夹爪目标控制函数
    def gripper_goal(self, goal):
        goal_msg = GripperCommand.Goal()
        # goal控制夹爪开合，0.04为开，0.0为合
        goal_msg.command.position = goal
        goal_msg.command.max_effort = 1.0

        self.get_logger().info(f"发送夹爪指令: position={goal}")
        self.gripper_client.send_goal_async(goal_msg)

    # 关节目标控制函数
    def joint_goal(self, positions, time_sec):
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
        point.positions = [math.radians(pos) for pos in positions]  # 将角度转换为弧度

        point.time_from_start = Duration(sec=time_sec)

        traj.points.append(point)

        # self.get_logger().info(f"发送关节指令: positions={positions}, time={time_sec}s")
        self.joint_publisher.publish(traj)

    def execute_pipeline(self):
        try:
            transform = self.tf_buffer.lookup_transform('panda_link1', 'panda_link3', rclpy.time.Time())
            # translation是geometry_msgs/Vector3类型, rotation是geometry_msgs/Quaternion类型
            t = transform.transform.translation
            r = transform.transform.rotation
            Roll, Pitch, Yaw = euler.quat2euler([r.w, r.x, r.y, r.z])
            Roll , Pitch, Yaw = Roll*180/3.1416, Pitch*180/3.1416, Yaw*180/3.1416
            
            self.get_logger().info(f'位置： x={t.x: .3f}, y={t.y: .3f}, z={t.z: .3f}')
            self.get_logger().info(f'欧拉角： Roll={Roll: .3f}, Pitch={Pitch: .3f}, Yaw={Yaw: .3f}')
            print('-----------------------------')
        except Exception as e:
            self.get_logger().info(f'无法获取变换: {str(e)}')

        if self.start:
            return
        self.start = True

        # 1. 打开夹爪
        self.gripper_goal(0.04)

        # 2. 移动到目标位置,角度
        # 设为初始位置
        target_positions = [90, 45, 90, 0, 0, 180, 0]
        self.joint_goal(target_positions, time_sec=3)
   

def main(args=None):
    rclpy.init(args=args)
    node = PipelineJointGripper()

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

