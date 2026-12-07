class Solution {
    public int[] searchRange(int[] nums, int target) {

        /*if(nums.length == 0){
                return new int[]{-1 , -1} ;
            }

        int[] arr = {-1 , -1};
        for(int i= 0 ; i<nums.length ; i++){
            if(nums[i] == target){
                if(arr[0] == -1){
                arr[0] = i ; 
                }
                arr[1] = i ;
            }
        }

        int last = -1 ;
        for(int j=0 ; j<nums.length ; j++){
            if(nums[j] == target){ 
                last = j ;
            }
        }
        arr[1] = last ; 
        
        return arr ;*/

        //that approch is Two binar search , complexity is O(log n )
        int left = 0 ;
        int right = nums.length -1  ;
        int first = -1 ;
        int last = -1 ;  
        while(left <= right){
            int mid = left + (right - left)/2 ;
            if(nums.length == 0){
                return new int[]{-1 , -1} ;
            }
            else if(nums[mid] == target){
                first = mid ;
                right = mid - 1 ;
            }
            else if(nums[mid] < target){
                left = mid + 1;
            }
            else{
                right = mid - 1 ; 
            }
        }

    int le = 0 ;
    int ri = nums.length - 1 ;
        while(le <= ri){
            int mid = le + (ri - le)/2 ;

            if(nums[mid] == target){
                last = mid ;
                le = mid + 1 ;
            }
            else if(nums[mid] < target){
                le = mid + 1;
            }
            else{
                ri = mid - 1 ; 
            }
        }   
        return new int[]{first , last} ;
        
    }
}