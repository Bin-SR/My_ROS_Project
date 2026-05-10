#include <ros/ros.h>
#include <cv_bridge/cv_bridge.h>
#include <sensor_msgs/image_encodings.h>  //图像编码格式
#include <opencv2/imgproc/imgproc.hpp>    //OpenCV的图像处理函数的头文件
#include <opencv2/highgui/highgui.hpp>    //OpenCV的图形化显示函数的头文件

//这是表明cv的命名空间，所有没有指定命名空间的函数优先调用cv中的同名函数
//为了简化，不需要每个函数前面都写cv::
using namespace cv;

//回调函数Cam_RGB_Callback，在每接收一帧图像时就被调用一次，如果相机30帧，则回调函数一秒被调用30次
void Cam_RGB_Callback(sensor_msgs::Image msg)
{
    //输入参数msg就是Image的消息包
    //定义一个OpenCV图像类型指针cv_ptr
    cv_bridge::CvImagePtr cv_ptr;
    try
    {
        //尝试把Image格式的msg消息包转换为OpenCV格式的图片对象，赋值给cv_ptr指针
        cv_ptr = cv_bridge::toCvCopy(msg, sensor_msgs::image_encodings::BGR8);
    }
    catch(cv_bridge::Exception& e)
    {   
        //由于转换的数据较多，所以可能会失败
        //转换失败时提供一个异常处理,避免整个节点程序挂掉
        ROS_ERROR("cv_bridge execption: %s", e.what());
        return;
    }

    //可以看到,这里就不需要写cv::Mat cv::imshow  
    Mat imgOriginal = cv_ptr->image;
    imshow("RGB", imgOriginal);
    waitKey(1);
    
}

int main(int argc, char  *argv[])
{
    //ros::init(argc, argv, "Wave_node");
    ros::init(argc, argv, "cv_img_node");
    ros::NodeHandle nh;

    //"kinect2/qhd/image_color_rect"
    //kinect2为相机名称， qhd为分辨率， image_color_rect为经过畸变矫正后的彩色图像
    ros::Subscriber rgb_sub = nh.subscribe("kinect2/qhd/image_color_rect", 1, Cam_RGB_Callback);

    //创建一个名为RGB的窗口，用于显示接收到的相机图像
    namedWindow("RGB");
    ros::spin();

    return 0;
}

