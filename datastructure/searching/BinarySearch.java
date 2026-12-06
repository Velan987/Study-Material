package datastructure.searching;


public class BinarySearch {

    static int binarySearch(int[] arr, int target) {

        if (arr == null || arr.length == 0) {
            return -1;
        }

        int low = 0;
        int high = arr.length - 1;

        while (low <= high) {

            // Calculate middle index safely
            int mid = low + (high - low) / 2;

            if (arr[mid] == target) {
                return mid;
            }

            if (arr[mid] < target) {

                // Target can only be in the right half
                low = mid + 1;

            } else {

                // Target can only be in the left half
                high = mid - 1;
            }
        }

        return -1;
    }

    public static void main(String[] args) {

        int[] arr = {2, 5, 8, 12, 16, 23, 38, 45, 56, 72};

        int target = 23;

        int result = binarySearch(arr, target);

        System.out.println("Index: " + result);
    }
}

