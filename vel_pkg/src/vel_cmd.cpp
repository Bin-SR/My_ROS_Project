#include <ros/ros.h>
#include <geometry_msgs/Twist.h>

int main(int argc, char  *argv[])
{
        ros::init(argc, argv, "vel_cmd");
        ros::NodeHandle nh;

        ros::Publisher Pub = nh.advertise<geometry_msgs::Twist>("/cmd_vel", 10);
        ros::Rate loop_rate(30);

        geometry_msgs::Twist vel_msg;

        vel_msg.linear.x = -0.1;
        vel_msg.linear.y = 0.0;
        vel_msg.linear.z = 0.0;
        vel_msg.angular.x = 0.0;
        vel_msg.angular.y = 0.0;
        vel_msg.angular.z = 0.0;

        while(ros::ok())
        {
            Pub.publish(vel_msg);
            loop_rate.sleep();
        }

        return 0;
}
