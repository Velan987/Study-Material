package datastructure.sorting;


import java.util.Arrays;

public class MergeSort {

    public static void mergeSort(int[] arr, int low, int high) {

        // Base case: zero or one element
        // low == high - array contains exactly one element
        // low > high - array is empty - both cases sorting not required
        if (low >= high) {
            return;
        }

        // Find the middle index safely
        // for large inputs low + high might cross the integer limit, to overcome that use below syntax
        int mid = low + (high - low) / 2;

        // Sort the left half
        mergeSort(arr, low, mid);

        // Sort the right half
        mergeSort(arr, mid + 1, high);

        // Merge both sorted halves
        merge(arr, low, mid, high);
    }

    private static void merge(int[] arr, int low, int mid, int high) {

        // Sizes of the two portions
        // array ranges are inclusive, for example 2 to 4 means {2,3,4}, size should be 3
        int n1 = mid - low + 1;
        // mid is already included in first array, basically it is mid+1 to high
        int n2 = high - mid;

        // Temporary arrays
        int[] left = new int[n1];
        int[] right = new int[n2];

        // Copy values into temporary arrays
        // low to mid
        for (int i = 0; i < n1; i++) {
            left[i] = arr[low + i];
        }
        //mid+1 to high
        for (int j = 0; j < n2; j++) {
            right[j] = arr[mid + 1 + j];
        }

        // Pointers for left, right and original array
        int i = 0;
        int j = 0;
        int k = low; // k should be low, not 0. we are changing in original array itself

        // Compare and merge
        while (i < n1 && j < n2) {

            if (left[i] <= right[j]) {
                arr[k] = left[i];
                i++;
            } else {
                arr[k] = right[j];
                j++;
            }

            k++;
        }

        // Copy remaining elements from left
        while (i < n1) {
            arr[k] = left[i];
            i++;
            k++;
        }

        // Copy remaining elements from right
        while (j < n2) {
            arr[k] = right[j];
            j++;
            k++;
        }
    }

    public static void main(String[] args) {

        int[] arr = {38, 12, 27, 43, 9, 31, 18, 25};

        mergeSort(arr, 0, arr.length - 1);

        System.out.println(Arrays.toString(arr));
    }
}

