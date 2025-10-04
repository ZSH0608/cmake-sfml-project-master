#include <iostream>
#include <string>
#include <cmath>
#include <iomanip>
using namespace std;
int hex_to_decimal(const string& hex){
    int l=hex.length();
    int decimal=0;
    int base=1;
    for(int i=l-1;i>=0;i--){
        if(hex[i]>='0'&&hex[i]<='9'){
            decimal+=(hex[i]-'0')*base;
        }
        else if (hex[i]>='a'&&hex[i]<='z'){
            decimal+=(hex[i]-'a'+10)*base;
        }
        else if (hex[i]>='A'&&hex[i]<='Z'){
            decimal+=(hex[i]-'A'+10)*base;
        }
        base*=16;
    }
    return decimal;
}
//16转10


string decimal_to_hex(int decimal){
    if(decimal==0){
        return "0";
    }
    string fex;
    string shuzi="0123456789ABCDEF";
    int yushu;
    while(decimal>0){
        yushu=decimal%16;
        fex=shuzi[yushu]+fex;
        decimal/=16;
    }
    return fex;
}
//10转16


bool isprime(int a){
    if(a<=1){
        return false;
    }
    for(int i=2;i<=sqrt(a);i++){
        if(a%i==0){
            return false;
        }
    }
    return true;
}
//素数判断


int main(){
   
    double a;
    cin>>a;
    int b=static_cast<int>(round(a));
    cout<<b<<endl;
    cout<<fixed<<setprecision(5)<<a;
    system("pause");
    return 0;
}
