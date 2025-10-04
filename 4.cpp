#include <iostream>
#include <algorithm>
#include <vector>

using namespace std;
int partition(vector<int>&array,int left,int right){
    int pivot_idx=left+rand()%(right-left+1);
    int pivot_value=array[pivot_idx];
    int idx=left;
    swap(array[right],array[pivot_idx]);
    for(int i=left;i<right;i++){
        if(array[i]<pivot_value){
            swap(array[idx],array[i]);
            idx++;
        }
    }
    swap(array[right],array[idx]);
    return idx;
}

void quick_select(vector<int>&array,int k,int left,int right){
    while(left<right){
        int pivot_idx=partition(array,left,right);
        if(pivot_idx==k){
            return;
        }
        else if(k<pivot_idx){
            right=pivot_idx-1;
        }
        else{
            left=pivot_idx+1;
        }
    }
}
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n,k;
    cin>>n>>k;
    vector <int> a(n);
    for(int i=0;i<n;i++){
        cin>>a[i];
    }
    quick_select(a,k,0,n-1);
    cout<<a[k];
    return 0;
}