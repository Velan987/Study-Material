package datastructure.sorting;

import java.util.Arrays;

public class HeapSort {

    static void heapSort(int[] arr) {
        int n = arr.length;

        // Step 1: Build Max Heap
        // i starts from the last non-leaf node and goes up to the root node
        // The last non-leaf node formula is floor(n/2 - 1)
        for (int i = n / 2 - 1; i >= 0; i--) {
            heapify(arr, n, i);
        }

        // Step 2: Extract maximum repeatedly
        for (int i = n - 1; i > 0; i--) {
            // Move maximum element to the end
            swap(arr, 0, i);

            // Restore Max Heap in remaining elements
            heapify(arr, i, 0);
        }
    }

    // Heapify function to maintain the Max Heap property
    static void heapify(int[] arr, int heapSize, int i) {
        // Assume the current node is the largest
        int largest = i;
        // Calculate the indices of left and right children
        int left = 2 * i + 1;
        int right = 2 * i + 2;

        // Check left child
        if (left < heapSize && arr[left] > arr[largest]) {
            largest = left;
        }

        // Check right child
        if (right < heapSize && arr[right] > arr[largest]) {
            largest = right;
        }

        // If parent is not the largest, swap
        if (largest != i) {

            swap(arr, i, largest);

            // Continue heapifying the affected subtree
            heapify(arr, heapSize, largest);
        }
    }

    static void swap(int[] arr, int i, int j) {

        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }

    public static void main(String[] args) {
        int[] arr = {4, 10, 3, 5, 1};
        heapSort(arr);
        System.out.println(Arrays.toString(arr));
    }
}

