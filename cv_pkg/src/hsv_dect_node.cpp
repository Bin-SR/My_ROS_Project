#include <ros/ros.h>
#include <cv_bridge/cv_bridge.h>
#include <sensor_msgs/image_encodings.h>  //图像编码格式
#include <opencv2/imgproc/imgproc.hpp>    //OpenCV的图像处理函数的头文件
#include <opencv2/highgui/highgui.hpp>    //OpenCV的图形化显示函数的头文件

#include <geometry_msgs/Twist.h>

//这是表明cv的命名空间，所有没有指定命名空间的函数优先调用cv中的同名函数
//为了简化，不需要每个函数前面都写cv::
using namespace cv;
using namespace std;

geometry_msgs::Twist Vel_msg;
ros::Publisher Vel_pub;

static int h_max = 40;
static int h_min = 10;

static int s_max = 255;
static int s_min = 90;

static int v_max = 255;
static int v_min = 0;
    

void Cam_RGB_Callback(sensor_msgs::Image Img_msg)
{
    //输入参数msg就是Image的消息包
    //定义一个OpenCV图像类型指针cv_ptr
    cv_bridge::CvImagePtr cv_ptr;
    try
    {
        //尝试把Image格式的msg消息包转换为OpenCV格式的图片对象，赋值给cv_ptr指针
        cv_ptr = cv_bridge::toCvCopy(Img_msg, sensor_msgs::image_encodings::BGR8);
    }
    catch(cv_bridge::Exception& e)
    {   
        //由于转换的数据较多，所以可能会失败
        //转换失败时提供一个异常处理,避免整个节点程序挂掉
        ROS_ERROR("cv_bridge execption: %s", e.what());
        return;
    }
    
    Mat imgOriginal = cv_ptr->image;
    Mat imgHSV, imgThreshold;

    // 获取图像的中心
    int cx = imgOriginal.cols / 2;
    int cy = imgOriginal.rows / 2;

    cvtColor(imgOriginal, imgHSV, COLOR_BGR2HSV);

    // 在HSV空间对直方图均衡化
    // 由于HSV中亮度V比较集中，所以阈值不宜设置，因此需要均衡化
    vector<Mat> hsvSplit;
    split(imgHSV, hsvSplit);
    equalizeHist(hsvSplit[2], hsvSplit[2]);
    merge(hsvSplit, imgHSV);
    
    // 根据HSV的最值，对HSV图像进行阈值分割
    inRange(imgHSV, Scalar(h_min, s_min, v_min), Scalar(h_max, s_max, v_max), imgThreshold);

    vector<vector<Point>> contours;
    findContours(imgThreshold, contours, RETR_EXTERNAL, CHAIN_APPROX_SIMPLE);

    if (contours.empty()){
        ROS_WARN("no object!!!");
        return;
    }

    int maxIdx = 0;
    double maxArea = 0;
    for (int i = 0; i < contours.size(); i++){
        double area = contourArea(contours[i]);
        if (area > maxArea){
            maxArea = area;
            maxIdx = i;
        }
    }

        // 计算矩
    Moments m = moments(contours[maxIdx]);

    if (m.m00 == 0) {
        cout << "invalid contour" << endl;
        return;
    }

    // 计算中心坐标
    int Target_x = int(m.m10 / m.m00);
    int Target_y = int(m.m01 / m.m00);

    circle(imgOriginal, Point(Target_x, Target_y), 5, Scalar(0, 255, 0), -1);

    int Err_angluar = Target_x - cx;
    int Err_linear = Target_y - cy;

    //使用简单的比例控制器，追踪目标原理在于将目标中心和图像中心重合
    Vel_msg.angular.z = -0.01 * Err_angluar;
    Vel_msg.linear.x = -0.01 * Err_linear;   

    Vel_pub.publish(Vel_msg);


    imshow("RGB", imgOriginal);
    imshow("HSV", imgHSV);
    imshow("Reslut", imgThreshold);
    waitKey(1);
}


int main(int argc, char *argv[])
{
    /* code */
    ros::init(argc, argv, "hsv_dect_node");
    ros::NodeHandle nh;
    Vel_pub = nh.advertise<geometry_msgs::Twist>("/cmd_vel", 10);
    ros::Subscriber sub = nh.subscribe("/kinect2/qhd/image_color_rect", 1, Cam_RGB_Callback);
    
    namedWindow("Threshold", WINDOW_AUTOSIZE);
    createTrackbar("hue_min", "Threshold", &h_min, 179);
    createTrackbar("hue_max", "Threshold", &h_max, 179);
    createTrackbar("sat_min", "Threshold", &s_min, 255);
    createTrackbar("sat_max", "Threshold", &s_max, 255);
    createTrackbar("val_min", "Threshold", &v_min, 255);
    createTrackbar("val_max", "Threshold", &v_max, 255);

    namedWindow("RGB");
    namedWindow("HSV");
 
    ros::spin();

    return 0;
}



