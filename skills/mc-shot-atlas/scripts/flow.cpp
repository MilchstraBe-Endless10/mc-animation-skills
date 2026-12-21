// 128x72 luma stream -> 10x5 sparse LK flow per frame pair, float32 dx/dy.
// Build with C++17 and OpenCV (core, video, imgproc). Zero motion is valid.
#include <opencv2/core.hpp>
#include <opencv2/video/tracking.hpp>
#include <opencv2/imgproc.hpp>
#include <fstream>
#include <iostream>
#include <vector>
#include <cmath>

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    cv::setNumThreads(1);
    std::ifstream in(argv[1], std::ios::binary);
    cv::Mat a, b, raw(72,128,CV_8UC1);
    std::vector<cv::Point2f> pts, next;
    std::vector<unsigned char> ok;
    std::vector<float> err;
    for (int y=10;y<=62;y+=13)
        for (int x=10;x<=118;x+=12) pts.emplace_back(x,y);
    while (in.read(reinterpret_cast<char*>(raw.data),72*128)) {
        cv::GaussianBlur(raw,b,cv::Size(5,5),1.1);
        if (!a.empty()) {
            cv::calcOpticalFlowPyrLK(a,b,pts,next,ok,err,cv::Size(11,11),2,
                    cv::TermCriteria(cv::TermCriteria::COUNT|cv::TermCriteria::EPS,12,.04));
            float out[100];
            for (size_t i=0;i<pts.size();++i) {
                auto d=next[i]-pts[i];
                bool good=ok[i] && err[i]<12 && std::abs(d.x)<21 && std::abs(d.y)<15;
                out[2*i]=good ? d.x : NAN;
                out[2*i+1]=good ? d.y : NAN;
            }
            std::cout.write(reinterpret_cast<char*>(out),sizeof out);
        }
        std::swap(a,b);
    }
    return (a.empty() || !in.eof() || in.gcount() || !std::cout) ? 1 : 0;
}
