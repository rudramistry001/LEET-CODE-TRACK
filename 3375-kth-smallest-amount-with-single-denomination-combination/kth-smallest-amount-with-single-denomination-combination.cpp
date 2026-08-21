#include <vector>
#include <numeric>
#include <algorithm>

using namespace std;

class Solution {
public:
    long long findKthSmallest(vector<int>& coins, int k) {
        int n = coins.size();
        
        // The max possible answer is if we only use the smallest coin k times
        long long min_coin = *min_element(coins.begin(), coins.end());
        long long high = min_coin * k; 
        long long low = 1;
        long long ans = high;

        // Precompute LCMs and signs (+1 or -1) for all valid combinations (subsets)
        vector<long long> lcms;
        vector<int> signs;

        // Iterate through all 2^n - 1 non-empty subsets
        for (int mask = 1; mask < (1 << n); ++mask) {
            long long current_lcm = 1;
            int set_bits = 0;
            bool overflow = false;

            for (int i = 0; i < n; ++i) {
                if ((mask >> i) & 1) {
                    set_bits++;
                    long long g = std::gcd(current_lcm, (long long)coins[i]);
                    
                    // Prevent overflow: if LCM exceeds our maximum possible answer, 
                    // it will never contribute to the count, so we can discard this subset.
                    if (high / (coins[i] / g) < current_lcm) {
                        overflow = true;
                        break;
                    }
                    current_lcm *= (coins[i] / g);
                }
            }

            if (!overflow) {
                lcms.push_back(current_lcm);
                // Odd length subsets are added (+1), even length subsets are subtracted (-1)
                signs.push_back((set_bits % 2 == 1) ? 1 : -1);
            }
        }

        // Binary search for the kth smallest amount
        while (low <= high) {
            long long mid = low + (high - low) / 2;
            long long count = 0;

            // Apply Principle of Inclusion-Exclusion
            for (size_t i = 0; i < lcms.size(); ++i) {
                count += (mid / lcms[i]) * signs[i];
            }

            if (count >= k) {
                ans = mid;          // Record potential answer
                high = mid - 1;     // Try to find a smaller valid amount
            } else {
                low = mid + 1;      // Amount too small, search higher
            }
        }

        return ans;
    }
};