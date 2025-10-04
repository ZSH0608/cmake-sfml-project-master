#include <iostream>
#include <vector>
#include <algorithm> // 用于 swap

using namespace std;

// 分区函数 (Lomuto partition scheme)
// 将数组 a 的 [left, right] 区间进行分区
// 返回枢轴（pivot）最终所在的索引
int partition(vector<int>& a, int left, int right) {
    // 随机选择一个枢轴可以有效避免最坏情况（O(N^2)）
    int pivot_idx = left + rand() % (right - left + 1);
    int pivot_val = a[pivot_idx];
    
    // 将枢轴换到最右边，方便处理
    swap(a[pivot_idx], a[right]);
    
    int store_idx = left;
    for (int i = left; i < right; ++i) {
        if (a[i] < pivot_val) {
            swap(a[store_idx], a[i]);
            store_idx++;
        }
    }
    // 将枢轴换回正确的位置
    swap(a[store_idx], a[right]);
    
    return store_idx;
}

// 快速选择函数
void quick_select(vector<int>& a, int left, int right, int k) {
    // 使用 while 循环代替递归，可以避免栈溢出
    while (left < right) {
        int pivot_idx = partition(a, left, right);
        
        if (pivot_idx == k) {
            // 找到了第 k 小的元素
            return;
        } else if (k < pivot_idx) {
            // 在左半部分继续查找
            right = pivot_idx - 1;
        } else {
            // 在右半部分继续查找
            left = pivot_idx + 1;
        }
    }
}


int main() {
    // 优化 C++ 的 cin/cout 速度，对于大数据量非常重要
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    // 初始化随机数种子，用于随机选择枢轴
    srand(time(0));

    int n;
    int k; // 题目的 k 是 0-indexed
    cin >> n >> k;
    
    vector<int> int_array(n);
    for (int i = 0; i < n; i++) {
        cin >> int_array[i];
    }

    // 调用快速选择算法
    quick_select(int_array, 0, n - 1, k);
    
    // 算法执行完毕后，int_array[k] 就是答案
    cout << int_array[k] << endl;
    
    return 0;
}