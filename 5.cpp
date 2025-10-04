#include <iostream>
#include <vector>
using namespace std;
struct Node{
    int data;
    Node*next;
    Node(int x):data(x),next(NULL){}
};
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n,m;
    cin>>n>>m;
   
    Node*head=new Node(1);
    Node*current=head;

    for(int i=2;i<=n;i++){
        current->next=new Node(i);
        current=current->next;
    }
    current->next=head;

for(int i=0;i<n;i++){
    for(int i=1;i<=m-1;i++){
        current=current->next;
    }
    Node *dele=current->next;
    cout<<dele->data<<(i==n-1?"":" ");
    current->next=dele->next;
    delete dele;
}
    cout<<endl;
    return 0; 
}