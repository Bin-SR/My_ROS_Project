#include <ros/ros.h>
#include <sensor_msgs/Imu.h>
#include <geometry_msgs/Twist.h>
#include <tf/tf.h>


ros::Publisher vel_pub;

void IMU_Callback(sensor_msgs::Imu msg)
{
    geometry_msgs::Twist vel_msg;
    if(msg.orientation_covariance[0] < 0){
        ROS_WARN("No data");
        ROS_WARN("cov=%f", msg.orientation_covariance[0]);
        //printf("orientation_covariance[0]=%f ", msg.orientation_covariance[0], "No data");
        //ROS_WARN("orientation_covariance[0]=%d ", orientation_covariance[0], "No data");
        return;
    }

    tf::Quaternion quaternion{
        msg.orientation.x,
        msg.orientation.y,
        msg.orientation.z,
        msg.orientation.w
    };

    double Roll, Pitch, Yaw;
    tf::Matrix3x3(quaternion).getRPY(Roll, Pitch, Yaw);
    // 把弧度转换为角度
    Roll = Roll * 180 / M_PI;
    Pitch = Pitch * 180 / M_PI;
    Yaw = Yaw * 180 / M_PI;
    ROS_INFO("Roll_R=%.0f  Pitch_R=%.0f  Yaw_R=%.0f", Roll, Pitch, Yaw);

    if(Yaw > 0){
        vel_msg.angular.z = -0.1;
    }
    if(Yaw < 0){
        vel_msg.angular.z = 0.1;
    }

    // vel_msg.angular.z = -0.1;
    // ROS_INFO("Pub");
    vel_pub.publish(vel_msg);
}

int main(int argc, char *argv[])
{
    ros::init(argc, argv, "imu_node");
    ros::NodeHandle nh;
    // 易混淆：这里定义速度发布者时，advertise内的数据类型是Twist，别写成Imu！！！
    vel_pub = nh.advertise<geometry_msgs::Twist>("cmd_vel", 10);
    ros::Subscriber Sub = nh.subscribe("/imu/data", 10, IMU_Callback);
    
    ros::spin();
    return 0;
}
