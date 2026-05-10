#include <ros/ros.h>
#include <nav_msgs/OccupancyGrid.h>

int main(int argc, char *argv[])
{
    ros::init(argc, argv, "map_pub_node");
    ros::NodeHandle nh;
    ros::Rate loop_rate(1);

    ros::Publisher map_pub = nh.advertise<nav_msgs::OccupancyGrid>("/map", 10);
   
    nav_msgs::OccupancyGrid map;
    map.header.frame_id = "map";
    map.header.stamp = ros::Time::now();

    map.info.origin.position.x = 0;
    map.info.origin.position.y = 0;
    map.info.resolution = 1.0;
    map.info.width = 4;
    map.info.height = 2;

    map.data.resize(4 * 2);
    map.data = {100, 100, 0, -1, 0, 0, 0, 0};
    

    while(ros::ok())
    {
        ROS_INFO("Pub");
        map_pub.publish(map);
        loop_rate.sleep();
    }

    return 0;
}