package datastructure.sorting;

// this is one of the use case of merge sort
/**
 * number of pairs of indices (i, j) in an array such that i < j and arr[i] > arr[j]. In plain terms, 
 * it counts how many pairs of elements are out of sorted order—a sorted array has 0 inversions, 
 * while a descending array of length n has the maximum n * (n - 1) / 2 inversions.
Example
For arr = [2, 4, 1, 3, 5], the inversion pairs are (2, 1), (4, 1), and (4, 3), giving a total count of 3

we can implement this in merge sort, while merging
When an element from the right half is smaller than the current element in the left half, it forms inversions with all remaining elements in the left half.
 */
public class CountInversion {
    static long count = 0;
    public static void mergeSort(int[] arr, int start, int end){
        // start == end, array contains exactly one element
        // start > end, array is empty
        if(start >= end){
            return;
        }

        int mid = start + (end-start)/2;

        mergeSort(arr, start, mid);

        mergeSort(arr, mid+1, end);

        merge(arr, start, mid, end);
    }
    public static void merge(int[] arr, int start, int mid, int end){
        int n1 = mid - start +1;
        int n2 = end - mid;

        int[] left = new int[n1];
        int[] right = new int[n2];

        // copy elements to left array
        for(int i=0; i<n1;i++){
            left[i] = arr[start+i];
        }

        // copy elements to right array
        for(int i=0; i<n2;i++){
            right[i] = arr[mid+i+1];
        }

        // Pointers for left, right and original array
        int i = 0;
        int j = 0;
        int k = start; // k should be low, not 0. we are changing in original array itself

        // Compare and merge
        while (i < n1 && j < n2) {

            if (left[i] <= right[j]) {
                arr[k] = left[i];
                i++;
            } else {
                // left element is greater than right element, so this forms an inversion
                // also all elements next to current in left array will also form an inversion
                // so increment count by current element + remaining element in left array, in next iteration j will be incremented, 
                // so other left elements with current j also should be considered in this iteration itself
                /**
                 * Left  = [2, 4]
                    Right = [1, 3]
                    When comparing 2 and 1:
                    - 1 < 2
                    - So (2, 1) is an inversion.
                    - But 1 is also smaller than 4.
                    - Therefore, (4, 1) is another inversion.
                 */
                count = count + n1 - i;
                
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

    public static long countInversions(int[] arr){
        mergeSort(arr, 0, arr.length-1);
        return count;
    }
    
    public static void main(String[] args) {
        int[] arr = {2, 4, 1, 3, 5};
        System.out.println(countInversions(arr));
    }
}
