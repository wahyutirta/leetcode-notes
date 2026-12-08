class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        int lengthMerged = nums1.length + nums2.length;
        boolean isEven = (lengthMerged % 2) == 0;

        int nums1Pos = 0;
        int nums2Pos = 0;

        // the last two values picked in merged order
        int prev = 0;
        int curr = 0;

        for (int i = 0; i <= lengthMerged / 2; i++) {
            if (nums2Pos < nums2.length && nums1Pos < nums1.length) {
                if (nums1[nums1Pos] <= nums2[nums2Pos]) {
                    prev = curr;
                    curr = nums1[nums1Pos];
                    nums1Pos++;
                } else {
                    prev = curr;
                    curr = nums2[nums2Pos];
                    nums2Pos++;
                }
            } else if (nums1Pos < nums1.length) {
                prev = curr;
                curr = nums1[nums1Pos];
                nums1Pos++;
            } else if (nums2Pos < nums2.length) {
                prev = curr;
                curr = nums2[nums2Pos];
                nums2Pos++;
            }
        }
        return isEven ? ((double) (prev + curr)) / 2 : (double) curr;
    }
}
