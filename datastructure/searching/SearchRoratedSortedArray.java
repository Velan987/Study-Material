package datastructure.searching;

public class SearchRoratedSortedArray {
    
static int searchRotatedArray(int[] arr, int target) {
    if (arr == null || arr.length == 0) {
        return -1;
    }

    int low = 0;
    int high = arr.length - 1;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (arr[mid] == target) {
            return mid;
        }
        /**
         * [4, 5, 6, 7, 1, 2, 3]
         * here mid is 7 and low is 4 and high is 3
         * low is than mid, that means from low to mid is sorted, so we can check if target is in that range or not
         * if mid is 1 and low is 4 and low > mid, that means small element is there after bigger one
         * so it is not sorted at left in that case right side is sorted, so we can check if target is in that range or not
         */
        // Left half is sorted
        if (arr[low] <= arr[mid]) {

            // Target lies in the sorted left half
            if (arr[low] <= target && target < arr[mid]) {
                high = mid - 1;
            } else {
                low = mid + 1;
            }

        } else {
            // Right half is sorted

            // Target lies in the sorted right half
            if (arr[mid] < target && target <= arr[high]) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
    }

    return -1;
}

    public static void main(String[] args) {
        int[] arr = {4, 5, 6, 7, 0, 1, 2};
        int target = 0;

        int result = searchRotatedArray(arr, target);

        System.out.println("Index: " + result);
    }
}
