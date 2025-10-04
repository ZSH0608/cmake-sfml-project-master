#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int main() {
    int N;
    cin>>N;
    vector <int> int_array(N);
    for(int i=0;i<N;i++){
        cin>>int_array[i];
    }
    sort(int_array.begin(),int_array.end());
    for(int i=0;i<N;i++){
        cout<<int_array[i]<<(i==N-1?"":" ");
    }
    return 0;
}
