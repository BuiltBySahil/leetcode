class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int first = 0 ;
        int last =  matrix.length * matrix[0].length - 1; //calculate the number of index
        int n = matrix[0].length ; // calculate the number of column 
        
        
        while(first <= last){
                int mid = first + (last - first)/2 ; 

                int row = mid / n ; //calculate the row index
                int column = mid % n ; // calculate the column index
                
                if(matrix[row][column] == target){
                    return true ;
                }
                else if(matrix[row][column] < target){
                    first = mid + 1 ;   
                }
                else{
                    last = mid - 1 ;
                }
            
        }
        return false ;
        
    } 
}