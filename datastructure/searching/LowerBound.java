package datastructure.searching;

// sorted array is required for this, if not sorted then sort it first and then apply this
public class LowerBound {
    
static int lowerBound(int[] arr, int target) {
    int low = 0;
    int high = arr.length - 1;
    int answer = arr.length;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (arr[mid] >= target) {
            answer = mid;
            high = mid - 1; // Look for an earlier valid position
        } else {
            low = mid + 1;
        }
    }

    return answer;
}

    public static void main(String[] args) {
        int[] arr = {1, 2, 4, 4, 5, 6, 8};
        int target = 4;

        int result = lowerBound(arr, target);

        System.out.println("Lower Bound Index: " + result);
    }
}
