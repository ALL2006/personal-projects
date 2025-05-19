#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

int maxSubArray(int* nums, int numsSize) {
    int maxSum = INT_MIN;
    int curSum = 0;
    for (int i = 0; i < numsSize; ++i) {
        curSum += nums[i];
        if (curSum > maxSum) {
            maxSum = curSum;
        }
        if (curSum < 0) {
            curSum = 0;
        }
    }
    return maxSum;
}

int main() {
    int numsSize;
    printf("请输入数组的大小：");
    scanf_s("%d", &numsSize);

    int* nums = (int*)malloc(numsSize * sizeof(int));
    if (nums == NULL) {
        printf("内存分配失败\n");
        return 1;
    }

    printf("请输入 %d 个整数：", numsSize);
    for (int i = 0; i < numsSize; ++i) {
        scanf_s("%d", &nums[i]);
    }

    int result = maxSubArray(nums, numsSize);
    printf("最大子序和是 %d\n", result);

    free(nums); // 释放动态分配的内存
    return 0;
}