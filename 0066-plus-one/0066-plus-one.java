import java.math.BigInteger;

class Solution {
    public int[] plusOne(int[] digits) {
    String s = "" ;
    for(int digit : digits){
        s +=digit ;
    }
    BigInteger num = new BigInteger(s);
    num = num.add(BigInteger.ONE);
    String str = String.valueOf(num);
    int[] arr = new int[str.length()];

    for(int i=0 ; i<digits.length;i++){
        arr[i] = Character.getNumericValue(str.charAt(i));
    }
    return arr ;
    }
}