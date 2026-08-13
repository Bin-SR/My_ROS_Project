#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import PoseStamped

from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

from builtin_interfaces.msg import Duration 

from moveit_msgs.srv import GetPositionIK       # MoveIt 的 IK 求解服务
from moveit_msgs.msg import PositionIKRequest   # 构造 IK 请求     

from rclpy.action import ActionClient
from control_msgs.action import GripperCommand
from control_msgs.action import FollowJointTrajectory

from enum import Enum

class State(Enum):
    IDLE            = 0    # 空闲状态，等待开始   
    OPEN_GRIPPER    = 1    # 打开夹爪，准备抓取
    MOVE_ABOVE      = 2    # 移动到目标上方，保持一定高度，避免碰撞
    MOVE_DOWN       = 3    # 向下移动，接近目标，准备抓取
    CLOSE_GRIPPER   = 4    # 关闭夹爪，完成抓取
    LIFT            = 5    # 抬起机械臂，避开障碍物

class Pick(Node):
    def __init__(self):
        super().__init__('auto_pick')
        self.state = State.OPEN_GRIPPER

        # self.busy可以理解为一个状态锁
        # 当机械臂正在执行某个动作时, 将self.busy设为True, 直到该动作完成再将self.busy设为False
        # 防止在动作完成前进入下一个状态 
        # False表示空闲, 可以执行新动作
        # True表示忙碌, 禁止执行新动作
        self.busy = False

        self.joint = ['panda_joint1','panda_joint2', 'panda_joint3', 'panda_joint4','panda_joint5','panda_joint6', 'panda_joint7']
        self.tar_x, self.tar_y, self.tar_z = map(float, input("Input x y z: ").split())

        # 创建服务请求
        self.req = GetPositionIK.Request()

        # IK client,客户端发送IK请求
        self.ik_client = self.create_client(GetPositionIK, '/compute_ik')
        while not self.ik_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("waiting for IK service...")

        # trajectory publisher
        self.traj_pub = self.create_publisher(JointTrajectory, '/panda_arm_controller/joint_trajectory', 10)
        
        # gripper action client
        self.gripper_client = ActionClient(self, GripperCommand, '/panda_hand_controller/gripper_cmd')  # '/panda_gripper/gripper_action'
        self.gripper_client.wait_for_server()

        # FollowJointTrajectory action client
        self.traj_client = ActionClient(self, FollowJointTrajectory, '/panda_arm_controller/follow_joint_trajectory')
        self.traj_client.wait_for_server()

        self.timer = self.create_timer(0.5, self.FSM)

    def FSM(self):
        # tar_x, tar_y, tar_z = 0.5, 0, 0.1

        if self.busy:
            return
        
        if self.state == State.OPEN_GRIPPER:
            self.get_logger().info("状态: OPEN_GRIPPER")
            self.open_gripper()
            self.state = State.MOVE_ABOVE
        
        elif self.state == State.MOVE_ABOVE:
            self.get_logger().info("状态: MOVE_ABOVE")
            self.move_to_pose(self.tar_x, self.tar_y, self.tar_z + 0.15)
            self.state = State.MOVE_DOWN

        elif self.state == State.MOVE_DOWN:
            self.get_logger().info("状态: MOVE_DOWN")
            self.move_to_pose(self.tar_x, self.tar_y, self.tar_z + 0.03)
            self.state = State.CLOSE_GRIPPER

        elif self.state == State.CLOSE_GRIPPER:
            self.get_logger().info("状态: CLOSE_GRIPPER")
            self.close_gripper()
            self.state = State.LIFT

        elif self.state == State.LIFT:
            self.get_logger().info("状态: LIFT")
            self.move_to_pose(self.tar_x, self.tar_y, self.tar_z + 0.3)
            self.state = State.IDLE

        elif self.state == State.IDLE:
            self.get_logger().info("状态: IDLE 抓取完成")
            exit(0)

    # open_gripper和close使用了action动作，action天生包含了goal, feedback, result
    # 我们在这里用了send_goal_async和add_done_callback, 只是没有在处理result callback
    # 因此不再需要self.busy 来控制状态锁了，action会自己处理好状态锁   
    def open_gripper(self):
        # GripperCommand 的 Goal 消息
        goal_msg = GripperCommand.Goal()

        goal_msg.command.position = 0.04
        goal_msg.command.max_effort = 2.0

        self.get_logger().info("发送夹爪指令: open")

        future = self.gripper_client.send_goal_async(goal_msg)
        future.add_done_callback(self.gripper_client_response_callback)

    def close_gripper(self):
        # GripperCommand 的 Goal 消息
        goal_msg = GripperCommand.Goal()

        goal_msg.command.position = 0.005
        goal_msg.command.max_effort = 100.0

        self.get_logger().info("发送夹爪指令: close")

        future = self.gripper_client.send_goal_async(goal_msg)
        future.add_done_callback(self.gripper_client_response_callback)

    def gripper_client_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:

            self.get_logger().info('夹取目标被拒绝')
            return

        self.get_logger().info('夹取目标已接受\n')

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.gripper_result_callback)

    def gripper_result_callback(self, future):
        result = future.result()
        self.get_logger().info('夹取结果: ' + str(result) + '\n')


    def move_to_pose(self, x, y, z):
        # 状态锁，在机械臂执行动作时禁止进入下一个状态
        self.busy = True
        pose = PoseStamped()

        # 整个机械臂的基参考系
        pose.header.frame_id = 'panda_link0'

        # 设定目标位姿
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.position.z = z

        pose.pose.orientation.x = 1.0
        pose.pose.orientation.y = 0.0
        pose.pose.orientation.z = 0.0
        pose.pose.orientation.w = 0.0

        self.req.ik_request.group_name = 'panda_arm'
        self.req.ik_request.robot_state.joint_state.name = self.joint
        self.req.ik_request.pose_stamped = pose

        future = self.ik_client.call_async(self.req)
        future.add_done_callback(self.ik_callback)

    def ik_callback(self, future):
        response = future.result()

        if response.error_code.val != 1:
            self.get_logger().error("IK failed")
            return
        self.get_logger().info("IK succeeded")

        # 关节角度列表，前7个是机械臂的关节
        joints = response.solution.joint_state.position[:7]
        self.send_traj(joints)

    def send_traj(self, joint):
        self.busy = True
        traj = JointTrajectory()
        goal_msg = FollowJointTrajectory.Goal()

        traj.joint_names = self.joint
        traj.points.append(JointTrajectoryPoint(positions=list(joint), time_from_start=Duration(sec=2)))

        goal_msg.trajectory = traj

        self.traj_pub.publish(traj)
        self.get_logger().info("轨迹已发布...")

        future = self.traj_client.send_goal_async(goal_msg)
        future.add_done_callback(self.traj_client_response_callback)

        '''
        self.get_clock().sleep_for(rclpy.duration.Duration(seconds=4))
        self.busy = False

        '''
    def traj_client_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error("轨迹目标被拒绝...")
            self.busy = False
            return
        self.get_logger().info("轨迹目标已接受...")

        # 等待结果
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.traj_result_callback)

    def traj_result_callback(self, future):
        result = future.result()
        print("轨迹结果: " + str(result) + '\n')
        # self.get_logger().info(result)
        self.busy = False

def main(args=None):
    rclpy.init(args=args)
    node = Pick()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()