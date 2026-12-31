class Solution {
    public String kthDistinct(String[] arr, int k) {
        HashMap<String,Integer> d = new HashMap<>();
        for(String i:arr){
            d.put(i,d.getOrDefault(i,0)+1);
        }
        for(String i:arr){
            if(d.get(i)==1) k--;
            if(k==0)    return i;
        }
        return "";
    }
}
