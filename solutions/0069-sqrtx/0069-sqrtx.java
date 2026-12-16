class Solution {
    public int mySqrt(int x) {

        if(x < 2){return x; }
        int left = 1;
        int right = x/2 ;

        while(left <= right){

        int mid = left + (right - left)/ 2;

         if (mid <= x / mid){
            left = mid + 1 ; 
         }
         else{
            right = mid - 1 ;
         }
        }
        return  right ;
    }
}


class Solution {
    public int mySqrt(int x) {

        // Handle 0 and 1
        if (x == 0 || x == 1) {
            return x;
        }

        int root = 0;

        // Check every number from 0 to x-1
        for (int i = 0; i < x; i++) {

            // Calculate square
            long product = (long) i * i;

            // If square is greater than x
            if (product > x) {
                return root;
            }
            else {
                root = i;
            }
        }

        return root;
    }
}
