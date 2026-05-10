#include <ros/ros.h>
#include <sensor_msgs/Imu.h>
#include <tf/tf.h>


void IMU_Callback(sensor_msgs::Imu msg)
{
    if(msg.orientation_covariance[0] < 0){
        printf("No data");
        printf("cov=%f", msg.orientation_covariance[0]);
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
    // 此时得到的RPY是弧度
    ROS_INFO("Original");
    ROS_INFO("Roll=%.0f    Pitch=%.0f    Yaw=%.0f", Roll, Pitch, Yaw);

    // 把弧度转换为角度
    Roll = Roll * 180 / M_PI;
    Pitch = Pitch * 180 / M_PI;
    Yaw = Yaw * 180 / M_PI;
    ROS_INFO("Revised RPY");
    ROS_INFO("Roll_R=%.0f  Pitch_R=%.0f  Yaw_R=%.0f", Roll, Pitch, Yaw);

}

int main(int argc, char *argv[])
{
    ros::init(argc, argv, "imu_node");
    ros::NodeHandle nh;

    ros::Subscriber Sub = nh.subscribe("/imu/data", 10, IMU_Callback);

    ros::spin();
    return 0;
}
