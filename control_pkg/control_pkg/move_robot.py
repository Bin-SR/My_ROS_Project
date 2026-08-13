# #!/usr/bin/env python3

# import rclpy
# from rclpy.node import Node

# from moveit.planning import MoveItPy
# from geometry_msgs.msg import PoseStamped


# class MoveRobot(Node):

#     def __init__(self):

#         super().__init__("move_robot")

#         self.get_logger().info("启动 MoveItPy...")

#         self.panda = MoveItPy(node_name="moveit_py")

#         self.arm = self.panda.get_planning_component("panda_arm")

#         self.move_to_pose()

#     def move_to_pose(self):

#         pose = PoseStamped()

#         pose.header.frame_id = "panda_link0"

#         pose.pose.position.x = 0.4
#         pose.pose.position.y = 0.0
#         pose.pose.position.z = 0.5

#         pose.pose.orientation.w = 1.0

#         self.arm.set_goal_state(
#             pose_stamped_msg=pose,
#             pose_link="panda_hand"
#         )

#         self.get_logger().info("开始规划...")

#         plan_result = self.arm.plan()

#         if plan_result:

#             self.get_logger().info("规划成功，开始执行")

#             self.panda.execute(plan_result.trajectory, controllers=[])

#         else:

#             self.get_logger().error("规划失败")


# def main():

#     rclpy.init()

#     node = MoveRobot()

#     rclpy.spin(node)

#     rclpy.shutdown()


# if __name__ == "__main__":
#     main()