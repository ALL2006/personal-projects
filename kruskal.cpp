#include <stdio.h>
#include <stdlib.h>

// 定义边结构体
typedef struct Edge {
    int src;
    int dest;
    int weight;
} Edge;

// 定义图结构体
typedef struct Graph {
    int V;
    int E;
    Edge* edges;
} Graph;

// 创建图
Graph* createGraph(int V, int E) {
    Graph* graph = (Graph*)malloc(sizeof(Graph));
    graph->V = V;
    graph->E = E;
    graph->edges = (Edge*)malloc(E * sizeof(Edge));
    return graph;
}

// 查找函数，用于查找元素的根节点
int find(int parent[], int i) {
    if (parent[i] == -1)
        return i;
    return find(parent, parent[i]);
}

// 合并函数，用于合并两个集合
void unionSets(int parent[], int x, int y) {
    int xRoot = find(parent, x);
    int yRoot = find(parent, y);
    parent[yRoot] = xRoot;
}

// 比较函数，用于对边按权重排序
int compareEdges(const void* a, const void* b) {
    Edge* edge1 = (Edge*)a;
    Edge* edge2 = (Edge*)b;
    return edge1->weight - edge2->weight;
}

// 克鲁斯克算法实现
void kruskalMST(Graph* graph) {
    Edge* result = (Edge*)malloc(graph->V * sizeof(Edge)); // 存储最小生成树的边
    int* parent = (int*)malloc(graph->V * sizeof(int));    // 用于查找和合并操作
    int e = 0;  // 结果数组的索引
    int i = 0;  // 边的索引

    // 步骤1：按权重对所有边进行排序
    qsort(graph->edges, graph->E, sizeof(Edge), compareEdges);

    // 步骤2：初始化父节点数组
    for (int v = 0; v < graph->V; v++)
        parent[v] = -1;

    // 步骤3：处理所有边
    while (e < graph->V - 1) {
        Edge nextEdge = graph->edges[i++];

        int x = find(parent, nextEdge.src);
        int y = find(parent, nextEdge.dest);

        // 如果包含该边不会形成环，则添加到结果中
        if (x != y) {
            result[e++] = nextEdge;
            unionSets(parent, x, y);
        }
    }

    // 输出最小生成树的边和总权重
    int totalWeight = 0;
    printf("最小生成树的边如下：\n");
    for (i = 0; i < e; i++) {
        printf("%d - %d: %d\n", result[i].src, result[i].dest, result[i].weight);
        totalWeight += result[i].weight;
    }
    printf("最小生成树的总权重为: %d\n", totalWeight);

    // 释放内存
    free(result);
    free(parent);
}

int main() {
    int V, E;

    // 用户输入顶点数和边数
    printf("请输入顶点数: ");
    scanf_s("%d", &V);
    printf("请输入边数: ");
    scanf_s("%d", &E);

    Graph* graph = createGraph(V, E);

    // 用户输入每条边的信息
    for (int i = 0; i < E; i++) {
        printf("请输入边 %d 的源点、终点和权重: ", i + 1);
        scanf_s("%d %d %d", &graph->edges[i].src, &graph->edges[i].dest, &graph->edges[i].weight);
    }

    // 执行克鲁斯克算法
    kruskalMST(graph);

    return 0;
}