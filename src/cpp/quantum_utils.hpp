// Header file for quantum utilities
#ifndef QUANTUM_UTILS_HPP
#define QUANTUM_UTILS_HPP

#include <vector>

namespace quantum {
    
    class SurfaceCode {
    public:
        SurfaceCode(int distance, double error_rate);
        
        double logical_error_rate(int rounds) const;
        std::vector<bool> measure_syndromes(int shots);
        
    private:
        int distance_;
        double error_rate_;
    };
    
    double calculate_spacetime_volume(
        const std::vector<int>& qubit_counts,
        const std::vector<int>& cycle_counts
    );
    
} // namespace quantum

#endif // QUANTUM_UTILS_HPP
