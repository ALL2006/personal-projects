#include <stdio.h>
#include <stdlib.h>

// 定义节点结构体
typedef struct Node {
    int weight;          // 权值
    struct Node* left;   // 左子节点
    struct Node* right;  // 右子节点
} Node;

// 创建新节点
Node* createNode(int weight) {
    Node* newNode = (Node*)malloc(sizeof(Node));
    newNode->weight = weight;
    newNode->left = NULL;
    newNode->right = NULL;
    return newNode;
}

// 比较函数，用于对节点数组排序
int compareNodes(const void* a, const void* b) {
    return (*(Node**)a)->weight - (*(Node**)b)->weight;
}

// 构建哈夫曼树
Node* buildHuffmanTree(int* weights, int size) {
    // 创建节点数组
    Node** nodes = (Node**)malloc(size * sizeof(Node*));
    for (int i = 0; i < size; i++) {
        nodes[i] = createNode(weights[i]);
    }

    // 哈夫曼树构建过程
    while (size > 1) {
        // 对节点按权值排序
        qsort(nodes, size, sizeof(Node*), compareNodes);

        // 取出权值最小的两个节点
        Node* left = nodes[0];
        Node* right = nodes[1];

        // 创建一个新的父节点，权值为两个子节点权值之和
        Node* parent = createNode(left->weight + right->weight);
        parent->left = left;
        parent->right = right;

        // 替换前两个节点为新的父节点
        nodes[0] = parent;
        for (int i = 1; i < size - 1; i++) {
            nodes[i] = nodes[i + 1];
        }

        size--;
    }

    // 返回根节点
    Node* root = nodes[0];
    free(nodes);
    return root;
}

// 计算哈夫曼树的带权路径长度（WPL）
int calculateWPL(Node* root, int depth) {
    if (root == NULL) return 0;
    if (root->left == NULL && root->right == NULL) {
        return root->weight * depth;
    }
    return calculateWPL(root->left, depth + 1) + calculateWPL(root->right, depth + 1);
}

// 释放树的内存
void freeTree(Node* root) {
    if (root != NULL) {
        freeTree(root->left);
        freeTree(root->right);
        free(root);
    }
}

int main() {
    int size;

    // 用户输入节点个数
    printf("请输入权值个数: ");
    scanf_s("%d", &size);

    // 用户输入权值
    int* weights = (int*)malloc(size * sizeof(int));
    printf("请输入各权值: ");
    for (int i = 0; i < size; i++) {
        scanf_s("%d", &weights[i]);
    }

    // 构建哈夫曼树
    Node* root = buildHuffmanTree(weights, size);

    // 计算并输出WPL
    int wpl = calculateWPL(root, 0);
    printf("最优二叉树的带权路径长度（WPL）为: %d\n", wpl);

    // 释放内存
    free(weights);
    freeTree(root);

    return 0;
}