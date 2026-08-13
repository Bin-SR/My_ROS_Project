#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer
import transforms3d.euler as euler

from geometry_msgs.msg import TransformStamped

class TFListener(Node):
    def __init__(self):
        super(TFListener, self).__init__('tf_listener')
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        self.timer = self.create_timer(1.0, self.Transform_Callback)

    def Transform_Callback(self):
        try:
            transform = self.tf_buffer.lookup_transform('panda_link0', 'panda_hand', rclpy.time.Time())
            # translation是geometry_msgs/Vector3类型(xyz)，rotation是geometry_msgs/Quaternion类型
            t = transform.transform.translation
            r = transform.transform.rotation

            self.get_logger().info(f'位置： x={t.x: .3f}, y={t.y: .3f}, z={t.z: .3f}')
            self.get_logger().info(f'旋转： x={r.x: .3f}, y={r.y: .3f}, z={r.z: .3f}, w={r.w: .3f}')
            Roll, Pitch, Yaw = euler.quat2euler([r.w, r.x, r.y, r.z])
            Roll , Pitch, Yaw = Roll*180/3.1416, Pitch*180/3.1416, Yaw*180/3.1416
            self.get_logger().info(f'欧拉角： Roll={Roll: .3f}, Pitch={Pitch: .3f}, Yaw={Yaw: .3f}')
            print('-----------------------------')
        except Exception as e:  
            self.get_logger().info(f'无法获取变换: {str(e)}')

def main(args=None):
    rclpy.init(args=args)
    node = TFListener()

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
