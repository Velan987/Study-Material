package datastructure.searching;

public class LastOccurrence {
// sorted space
static int lastOccurrence(int[] arr, int target) {
    int low = 0;
    int high = arr.length - 1;
    int answer = -1;

    while (low <= high) {
        int mid = low + (high - low) / 2;

        if (arr[mid] == target) {
            answer = mid;
            low = mid + 1; // Search right
        } else if (arr[mid] < target) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }

    return answer;
}

    public static void main(String[] args) {
        int[] arr = {1, 2, 2, 2, 3, 4, 5};
        int target = 2;
        int result = lastOccurrence(arr, target);
        System.out.println("Last occurrence of " + target + " is at index: " + result);
    }
}
