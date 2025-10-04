#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

struct Student{
    string name;
    int year,month,day,id;
};

bool Compare(const Student&a,const Student&b){
    if(a.year!=b.year){
        return a.year<b.year;
    }
    if (a.month != b.month) {return a.month < b.month;}
    if (a.day != b.day){return a.day < b.day;}
    return a.id>b.id;
}

int main() {
    int n;
    cin>>n;
    vector <Student> students(n);
    for(int i=0;i<n;i++){
        cin>>students[i].name>>students[i].year>>students[i].month>>students[i].day;
        students[i].id=i;
    }
    sort(students.begin(),students.end(),Compare);

    for (vector<Student>:: const_iterator stu = students.begin(); stu != students.end(); ++stu) {
        cout << stu->name << endl;
    }
    return 0;
}
