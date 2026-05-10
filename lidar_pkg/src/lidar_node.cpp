#include <ros/ros.h>
#include <sensor_msgs/LaserScan.h>

void Lidar_CallBack(sensor_msgs::LaserScan scan)
{
    float Mid_distance = scan.ranges[180];
    ROS_INFO("Mid_distance = %f m", Mid_distance);
}

int main(int argc, char *argv[])
{
    setlocale(LC_ALL, ""); //设置中文编码
    ros::init(argc, argv, "lidar_node");
    ros::NodeHandle nh;

    ros::Subscriber Sub = nh.subscribe("/scan", 10, &Lidar_CallBack);
    //ros::Subscriber Sub = nh.subscribe("my_Topic_Wave", 10, Wave_callback);
    printf("Get Laser_data");

    while(ros::ok()){
        ros::spinOnce();
    }
    return 0;
}