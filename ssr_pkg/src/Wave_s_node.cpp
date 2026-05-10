#include <ros/ros.h>
#include <std_msgs/String.h>

int main(int argc, char  *argv[])
{
    int i;
    /* code */
    // 每一次写新的节点node,在ros::init都需要该名字name_node!!!
    ros::init(argc, argv, "Wave_s_node");
    // 实例化 NodeHandle, 这是提供Node和ROS之间的通信接口
    ros::NodeHandle nh;
    // 实例化发布者 Publisher
    // pub = nh.advertise<std_msgs::String>("Topic_name", Queue_size) 
    // Queue_size
    ros::Publisher Pub = nh.advertise<std_msgs::String>("my_Topic_Wave_s", 10); 

    ros::Rate loop_rate(1);

    printf("hello world\n");
    printf("\n");
    printf("hello world4\n");

    while(ros::ok()){
        //printf("33333\n");
        i = i + 1;
        ROS_INFO("num=%d", i);
        std_msgs::String msg;
        msg.data = "xyz";
        Pub.publish(msg);
        loop_rate.sleep();
    }
    return 0;
}
