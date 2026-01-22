// C++ implementation of critical scheduling algorithms
#include <vector>
#include <queue>
#include <cmath>

class DynamicScheduler {
private:
    int distance;
    double error_rate;
    std::vector<double> syndrome_history;
    
public:
    DynamicScheduler(int d, double e) : distance(d), error_rate(e) {}
    
    bool needs_detection(double current_syndrome_quality) {
        // Adaptive threshold calculation
        double threshold = 0.8;
        if (!syndrome_history.empty()) {
            double avg = 0.0;
            for (double s : syndrome_history) {
                avg += s;
            }
            avg /= syndrome_history.size();
            threshold = 0.9 - std::min(0.3, avg / 100.0);
        }
        return current_syndrome_quality < threshold;
    }
    
    void add_syndrome(double quality) {
        syndrome_history.push_back(quality);
        if (syndrome_history.size() > 100) {
            syndrome_history.erase(syndrome_history.begin());
        }
    }
};
