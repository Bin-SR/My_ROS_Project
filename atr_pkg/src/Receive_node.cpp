#include <ros/ros.h>
#include <std_msgs/String.h>

// define a callback function
void Wave_callback(std_msgs::String msg){
    //打印出msg.data，但报错了，需要用c_str()把string转为char*指针数组
    ROS_INFO(msg.data.c_str());

}

void Wave_s_callback(std_msgs::String msg){
    //打印出msg.data，但报错了，需要用c_str()把string转为char*指针数组
    ROS_WARN(msg.data.c_str());

}

int main(int argc, char  *argv[])
{
    /* code */
    // setlocale(LC_ALL, ""); //用于显示中文 ”“ 或者 “zh_CN.UTF-8”
    ros::init(argc, argv, "Receive_node");
    ros::NodeHandle nh;
    // 用nh调用出订阅者，nh.subscribe("Topic_name", Queue_size, Function_callback);
    // 注意这里回调函数作为nh.subscribe的参数，不需要输入参数，即只需要函数名
    ros::Subscriber Sub = nh.subscribe("my_Topic_Wave", 10, Wave_callback);
    ros::Subscriber Sub_2 = nh.subscribe("my_Topic_Wave_s", 10, Wave_s_callback);

    printf("123\n");
    
    while(ros::ok()){
        // ros::spinOnce()的作用：处理一次回调函数队列的消息之后，立刻返回，查看是否有新消息
        ros::spinOnce();
    }
    return 0;

}
