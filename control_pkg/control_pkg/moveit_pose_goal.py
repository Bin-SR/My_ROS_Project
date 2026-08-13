#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import PoseStamped

from moveit_msgs.srv import GetPositionIK       # MoveIt 的 IK 求解服务
# from moveit_msgs.msg import PositionIKRequest   # 构造 IK 请求
# 最终发送给 controller 的轨迹
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

from builtin_interfaces.msg import Duration


class MoveItPoseGoal(Node):

    def __init__(self):
        super().__init__('moveit_pose_goal')
        self.started = False
        self.joint = ['panda_joint1','panda_joint2', 'panda_joint3', 'panda_joint4','panda_joint5','panda_joint6', 'panda_joint7']
        
        # 创建服务请求
        self.req = GetPositionIK.Request()

        # IK client,客户端发送IK请求
        # /compute_ik 是 MoveIt 中默认的 IK 服务名称
        self.ik_client = self.create_client(
            GetPositionIK,
            '/compute_ik'
        )

        while not self.ik_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待 IK 服务...')

        # trajectory publisher
        # /panda_arm_controller/joint_trajectory 是控制器订阅的轨迹话题
        self.traj_pub = self.create_publisher(
            JointTrajectory,
            '/panda_arm_controller/joint_trajectory',
            10
        )

        self.create_timer(2.0, self.run)

    def run(self):
        # 防止反复执行
        if self.started:
            return

        self.started = True

        self.move_to_pose(
            x=0.4,
            y=0.4,
            z=0.4
        )

    def move_to_pose(self, x, y, z):
        # ik_req = PositionIKRequest()  # MoveIt 的 IK 请求类型

        pose = PoseStamped()
        # 这里指定了目标pose相对于哪个坐标系，通常是机器人基座坐标系(panda_link0)
        pose.header.frame_id = 'panda_link0'
        
        # 位置
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.position.z = z

        # 姿态：末端朝下
        pose.pose.orientation.x = 1.0
        pose.pose.orientation.y = 0.0
        pose.pose.orientation.z = 0.0
        pose.pose.orientation.w = 0.0

        # 指定机械臂
        # ik_req.group_name = 'panda_arm'
        self.req.ik_request.group_name = 'panda_arm'
        # 指定参与IK的关节
        # ik_req.robot_state.joint_state.name = ['panda_joint1','panda_joint2', 'panda_joint3', 'panda_joint4','panda_joint5','panda_joint6','panda_joint7']
        self.req.ik_request.robot_state.joint_state.name = self.joint
        # 指定目标pose
        # ik_req.pose_stamped = pose
        self.req.ik_request.pose_stamped = pose

        # 将 IK 请求嵌入到服务请求中， 完整请求
        # req.ik_request = ik_req

        # 异步调用 IK,即真正调用Moveit IK,进行逆运动学求解。结果会在 ik_response_callback 中处理
        future = self.ik_client.call_async(self.req)

        future.add_done_callback(self.ik_response_callback)

    def ik_response_callback(self, future):
        # 获取response
        response = future.result()

        if response.error_code.val != 1:

            self.get_logger().error('IK 求解失败')
            return

        self.get_logger().info('IK 求解成功')
        # 获取关节角度，前7个是机械臂的关节，后面可能还有手爪的关节
        joints = response.solution.joint_state.position[:7]
        self.get_logger().warn('数组长度 ' + str(len(joints)))
        # self.get_logger().info('求解的关节角度: ' + str(joints))

        self.send_trajectory(joints)

    def send_trajectory(self, joints):

        traj = JointTrajectory()
        # point = JointTrajectoryPoint()

        traj.joint_names = self.joint
        traj.points.append(JointTrajectoryPoint(positions=list(joints), time_from_start=Duration(sec=3)))

        self.traj_pub.publish(traj)

        self.get_logger().info('轨迹已发送')

def main(args=None):

    rclpy.init(args=args)

    node = MoveItPoseGoal()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()