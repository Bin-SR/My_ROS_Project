#include <ros/ros.h>
#include <my_msgs/Test.h>


void my_msgs_Callback(my_msgs::Test msg)
{
    ROS_INFO(msg.grade.c_str());
    ROS_WARN("Star :%d", msg.star);
    ROS_INFO(msg.data.c_str());
    printf("\n");
}
int main(int argc, char *argv[])
{
    ros::init(argc, argv, "Receive_my_msgs");
    ros::NodeHandle nh;
    ros::Subscriber Sub = nh.subscribe("my_msgs_Topic", 10, my_msgs_Callback);

    ros::spin();
    return 0;
}
