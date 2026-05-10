#include <ros/ros.h>
#include <std_msgs/String.h>

int main(int argc, char  *argv[])
{
    int i;
    /* code */
    // 在这里要定义node的名字，并且不能和其他node名字相同，否则报错
    ros::init(argc, argv, "Wave_node");
    // 实例化 NodeHandle, 这是提供Node和ROS之间的通信接口
    ros::NodeHandle nh;
    // 实例化发布者 Publisher
    // pub = nh.advertise<std_msgs::String>("Topic_name", Queue_size) 
    // Queue_size为缓存长度，即消息队列中最大可以存放多少个消息
    ros::Publisher Pub = nh.advertise<std_msgs::String>("my_Topic_Wave", 10); 
    // loop_rate(num); num表示一秒发送几次
    ros::Rate loop_rate(1);

    printf("hello world\n");

    while(ros::ok()){
        //printf("1222123\n");
        i = i + 1;
        ROS_INFO("num=%d", i);
        std_msgs::String msg;
        msg.data = "abc";
        Pub.publish(msg);
        loop_rate.sleep();
    }
    return 0;
}
