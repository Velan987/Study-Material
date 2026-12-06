package datastructure.sorting;

import java.util.Arrays;

public class QuickSort {
    static void quickSort(int[] arr, int start, int end){
        // base case for recursion
        // if start == end then only one element
        // start > end, no element, both cases sorting not needed
        if(start >= end){
            return ;
        }
        int pivot = partition(arr, start, end);

        quickSort(arr, start, pivot-1);
        quickSort(arr, pivot+1, end);
    }

    /**
     * will take last element as pivot and arrange all elements before that 
     * and place pivot in its correct sorted position
     * every partition() call will put one number in its correct position
     */
    static int partition(int[] arr, int start, int end){
        int pivot = arr[end];

        int i = start;
        // we sent length-1 as the end index, thats why iterating j till j<end, which means one element before pivot
        // 8, 3, 1, 7, 0, 10, 2
        // In below for loop we are arranging elements before pivot i.e , 8, 3, 1, 7, 0, 10
        // for comparison alone we use pivot, for swapping we use i only
        // we will compare every elements with pivot and will do n number of swaps, n - number of elements smaller than pivot
        // in above example there are 2 elements smaller than pivot, so 2 swaps will be done, after swap
        // BASICALLY PUTTING ALL ELEMENTS SMALLER THAN PIVOT AT START OF THE ARRAY.
        // 1, 0, 8, 7, 3, 10, 2 - now i will be 2, that is the correct place for pivot, swap pivot
        for(int j= start; j< end; j++){
            if(arr[j] <= pivot){
                // swap i and j and increment i for next swap
                int tmp = arr[i];
                arr[i] = arr[j];
                arr[j] = tmp;

                i++;
            }
        }

        // swap pivot to its correct position
        arr[end] = arr[i];
        arr[i] = pivot;
        // 1, 0, 2, 7, 3, 10, 8 - after pivot swap, every elements smaller than pivot will be left side of pivot
        // before and after pivot elements might not be sorted, only pivot is at correct position

        return i;
    }


    public static void main(String[] args) {
        int[] arr = {8, 3, 1, 7, 0, 10, 2};
        quickSort(arr, 0, arr.length - 1);
        System.out.println(Arrays.toString(arr));
    }
}
