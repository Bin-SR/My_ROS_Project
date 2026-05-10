#include <ros/ros.h>
#include <sensor_msgs/LaserScan.h>
#include <geometry_msgs/Twist.h>
#include <cmath>

ros::Publisher vel_pub;

enum State{
    FORWARD,
    BACKWARD
};

State Current_state = FORWARD;

void Lidar_CallBack(sensor_msgs::LaserScan scan)
{
    geometry_msgs::Twist vel_msgs;
    float Mid_distance = scan.ranges[180];
    ROS_INFO("Mid_distance = %f m", Mid_distance);

    if(Mid_distance < 1){
        Current_state = BACKWARD;
        // vel_msgs.linear.x = -0.2;
    }
    else if(Mid_distance > 4){
        // vel_msgs.linear.x = 0.2;
        Current_state = FORWARD;
    }
    
    if(Current_state == FORWARD){
        vel_msgs.linear.x = 0.2;
    }
    else{
        vel_msgs.linear.x = -0.2;
    }
    vel_pub.publish(vel_msgs);
}

int main(int argc, char *argv[])
{
    // setlocale(LC_ALL, ""); //设置中文编码
    ros::init(argc, argv, "lidar_node");
    ros::NodeHandle nh;

    vel_pub = nh.advertise<geometry_msgs::Twist>("cmd_vel", 10);
    ros::Subscriber Sub = nh.subscribe("/scan", 10, &Lidar_CallBack);
    //example: ros::Subscriber Sub = nh.subscribe("my_Topic_Wave", 10, Wave_callback);
    printf("Get Laser_data");

    ros::Rate loop_rate(30);

    while(ros::ok()){

        ros::spinOnce();

    }
    return 0;
}