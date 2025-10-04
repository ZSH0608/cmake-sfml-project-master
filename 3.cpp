#include <iostream>
#include <algorithm>
#include <stack>
#include <vector>
#include <string>
using namespace std;

string balanceBrackets(const string&s){
    string result;
    stack<int>left_bracket_idx;
    vector<string>part(s.length());
    if(s.empty()){
        return""; 
    }
    
    for(string::size_type i=0;i<s.length();++i){
        char c=s[i];
        if(c=='('||c=='['){
            left_bracket_idx.push(i);
        }

        else if(c==')'||c==']'){
            if(c==')'){
                if(!left_bracket_idx.empty()&&s[left_bracket_idx.top()]=='('){
                part[i]=')';
                part[left_bracket_idx.top()]='(';
                    left_bracket_idx.pop();
                }
                else{
                part[i]="()";
                }
            }
            else{
                 if(!left_bracket_idx.empty()&&s[left_bracket_idx.top()]=='['){
                part[i]="]";
                part[left_bracket_idx.top()]="[";
                    left_bracket_idx.pop();
                }
                else{
                part[i]="[]";
                }   
            }
        }
        
    }
    while(!left_bracket_idx.empty()){
        if(s[left_bracket_idx.top()]=='['){
            part[left_bracket_idx.top()]="[]";
            left_bracket_idx.pop();
        }
        else{
            part[left_bracket_idx.top()]="()";
            left_bracket_idx.pop();
        }
    }

    for(vector<string>::size_type i=0;i<part.size();++i){
        result+=part[i];
    }
    return result;
}
int main(){
    string s;
    cin>>s;
    cout<<balanceBrackets(s);
    return 0;
}
   