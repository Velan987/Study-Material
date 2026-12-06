package datastructure.sorting;

public class BubbleSort {
    static void bubbleSort(int[] input){
        int n = input.length;
        // outer loop represents number of passes needed
        for(int i=0; i< n-1; i++){
            boolean swapped = false;
            // we are comparing j with j+1, so iterate til n-1
            // every Pass one element will be placed at correct position from end, so n-i-1
            for(int j=0; j< n-i-1; j++){
                // each time will compare j with next element
                if(input[j] > input[j+1]){
                    int tmp = input[j];
                    input[j] = input[j+1];
                    input[j+1] = tmp;
                    swapped = true;
                }
            }
            // No swaps means array is sorted
            if (!swapped) {
                break;
            }
        }
        for(int i: input){
            System.out.print(i +" ");
        }
    }

    public static void main(String[] args) {
        int[] input = new int[]{5,4,1,8,3};
        bubbleSort(input);
    }
}
