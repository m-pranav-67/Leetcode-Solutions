class Solution {
    public int numWaterBottles(int n, int Ex) {
        int drink = n;
        while(n>=Ex){
            drink +=(n/Ex);
            n=(n/Ex)+(n%Ex);
        }
        return drink;
    }
}