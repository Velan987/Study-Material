package datastructure.sorting;

public class InsertionSort {
    public static void insertionSort(int[] arr){
        int n = arr.length;
        // arr[0] - will be the sorted portion
        for(int i=1; i< n; i++){
            // this key we need to place correct position in sorted portion
            int key = arr[i];
            // last index of sorted portion
            int j = i-1;

            // Shift elements greater than key to the right
            while(j >=0 && arr[j] > key){
                arr[j+1] = arr[j];
                j --;
            }
            // insert key in sorted portion 
            /**
             * When the loop ends, j is either:
                - -1, meaning the key belongs at index 0, or
                - the index of an element smaller than or equal to the key.
                Therefore, j + 1 is the correct insertion position.
             */
            arr[j+1] = key;
        }
    }
    public static void main(String[] args) {

        int[] arr = {5, 2, 8, 1, 3};

        insertionSort(arr);

        for (int num : arr) {
            System.out.print(num + " ");
        }
    }
}
