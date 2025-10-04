#include <iostream>
#include <string>
#include <sstream>
using namespace std;
class Node{
public:
    int num ;
    Node*next;
    Node(int n):num(n),next(NULL){}
};
class List{
private:
    Node*head;
    Node*tail;
    int nodeCount;
public:
    List():head(NULL),tail(NULL),nodeCount(0){}
    void Insert(int n){
        Node *temp=new Node(n);
        if(head==NULL){
            head=tail=temp;
            nodeCount++;
        }
        else{
            tail->next=temp;
            tail=temp;
            nodeCount++;
        }
    }
    void rotate(){
        Node*current=head;
        Node*temp;
        Node*next;
        tail=head;
        while(current!=NULL){
            next=current->next;
            current->next=temp;
            temp=current;
            current=next;
        }
        head=temp;
    }

    Node* gethead(){
        return head;
    }

    List operator+(List&other){
        this->rotate();
        other.rotate();

        Node*curr_this=this->head;
        Node*curr_other=other.head;

        List result;
        Node*current=result.head;
        int carry=0;

        while(curr_other!=NULL||curr_this!=NULL||carry>0){
            int valThis = (curr_this != NULL) ? curr_this->num : 1;
            int valOther = (curr_other != NULL) ? curr_other->num : 1;


            carry=(curr_other->num*curr_this->num+carry)/10;
            int digit=(curr_other->num*curr_this->num+carry)%10;
            result.Insert(digit);

            curr_other=curr_other->next;
            curr_this=curr_this->next;
        }
        return result;
    }

    void Print(){
        Node*current=head;
        while(current!=NULL){
            cout<<current->num;
            if(current->next!=NULL){
                cout<<" ";
            }
            current=current->next;
        }
        cout<<endl;
    } 
};
int main(){
    List A,B;
    int num;
    string line;
    getline(cin,line);
    istringstream iss1(line);
    while(iss1>>num){
        A.Insert(num);
    }

    getline(cin,line);
    istringstream iss2(line);
    while(iss2>>num){
        B.Insert(num);
    }

    if(A.gethead()==NULL&&B.gethead()!=NULL){
        B.rotate();
        B.Print();
        return 0;
    }
    else if(B.gethead()==NULL&&A.gethead()!=NULL){
        A.rotate();
        A.Print();
    }
    else if(A.gethead()==NULL&&B.gethead()==NULL){
        cout<<"NULL"<<endl;
        return 0;
    }
    List list;
    list=A+B;
    list.Print();
    return 0;
}