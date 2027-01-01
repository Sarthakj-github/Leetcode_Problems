// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(long int n) {
        long int i=1,j=n;
        long int ans=0;
        while(i<=j){
            long int m=(long int)((i+j)/2);
            if(isBadVersion(m)){
                ans=m;
                j=m-1;
            }
            else{
                i=m+1;
            }
        }
        return ans;
    }
};
