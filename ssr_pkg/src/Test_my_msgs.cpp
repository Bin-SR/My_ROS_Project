#include <ros/ros.h>
#include <std_msgs/String.h>
#include <my_msgs/Test.h>

int main(int argc, char *argv[])
{

    ros::init(argc, argv, "Test_my_msgs");
    ros::NodeHandle nh;
    ros::Publisher Test_Pub = nh.advertise<my_msgs::Test>("my_msgs_Topic", 10);
    ros::Rate loop_rate(1);

    my_msgs::Test msg;
    msg.grade = "Top";
    msg.star = 10;
    msg.data = "go go go";

    while(ros::ok())
    {   
        ROS_INFO("1212");
        Test_Pub.publish(msg);
        loop_rate.sleep();
    }


    return 0;
}



