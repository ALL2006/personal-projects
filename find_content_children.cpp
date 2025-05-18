#include <stdio.h>
#include <stdlib.h>

// 用于 qsort 的比较函数
int compare(const void* a, const void* b) {
    return (*(int*)a - *(int*)b);
}

int findContentChildren(int g[], int gLength, int s[], int sLength) {
    // 先对胃口值和饼干尺寸进行升序排序
    qsort(g, gLength, sizeof(int), compare);
    qsort(s, sLength, sizeof(int), compare);

    int count = 0; // 满足的孩子数量
    int j = 0;     // 饼干索引

    // 遍历饼干列表和孩子列表
    while (count < gLength && j < sLength) {
        // 如果当前饼干能满足当前孩子的胃口值，移动到下一个孩子
        if (g[count] <= s[j]) {
            count++;
        }
        j++; // 总是移动到下一个饼干
    }

    return count;
}

int main() {
    int gLength, sLength;

    // 提示用户输入孩子数量
    printf("请输入孩子的数量: ");
    scanf_s("%d", &gLength);

    // 动态分配内存存储孩子的胃口值
    int* g = (int*)malloc(gLength * sizeof(int));
    if (g == NULL) {
        fprintf(stderr, "内存分配失败！");
        return 1;
    }
    printf("请输入每个孩子的胃口值（用空格分隔）: ");
    for (int i = 0; i < gLength; i++) {
        scanf_s("%d", &g[i]);
    }

    // 提示用户输入饼干数量
    printf("请输入饼干的数量: ");
    scanf_s("%d", &sLength);

    // 动态分配内存存储饼干的尺寸
    int* s = (int*)malloc(sLength * sizeof(int));
    if (s == NULL) {
        fprintf(stderr, "内存分配失败！");
        free(g);
        return 1;
    }
    printf("请输入每个饼干的尺寸（用空格分隔）: ");
    for (int i = 0; i < sLength; i++) {
        scanf_s("%d", &s[i]);
    }

    int result = findContentChildren(g, gLength, s, sLength);
    printf("可以满足的孩子数量：%d\n", result);

    // 释放动态分配的内存
    free(g);
    free(s);

    return 0;
}