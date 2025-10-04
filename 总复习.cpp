#include <iostream>
#include <string>
#include <sstream>
#include <cmath>
using namespace std;
//判断素数
bool isprime(int a){
    if(a<=1){
        return false;
    }
    for(int i=2;i<sqrt(a);i++){
        if(a%i==0){
            return false;
        }
    }
    return true;
}

class Node{
public:
    int num;
    Node*next;
    Node(int n):num(n),next(NULL){}
};
class List{
private:
    Node*head;
    Node*tail;
    int nodeCount;
public:
    List():head(NULL),tail(NULL){}
    //链表旋转
    void Rotate(){
        Node*current=head;
        Node*prev=NULL;
        Node*next=NULL;

        tail=head;
        while(current!=NULL){
            next=current->next;
            current->next=prev;
            prev=current;
            current=next;
        }
        head=prev;
    }
    
    void Insert(int n){}
};
int main(){
    int n;
    string line;
    List list1,list2;

    getline(cin,line);
    istringstream iss1(line);
    while(iss1>>n){
        list1.Insert(n);
    }

    getline(cin,line);
    istringstream iss2(line);
    while(iss2>>n){
        list2.Insert(n);
    }
    system("pause");
    return 0;
}