// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;


int main() {
    int a,b;
    cin >> a >>b;
    // bruteforce
    
    // int gcd=0;

    // for(int i=min(a,b);i>=0;i--)
    // {
    //     if(a%i==0 && b%i==0)
    //     {
    //         gcd = i;
    //         break;
    //     }
    // }

    // cout << "GCD is " << gcd;

    // Using euclidean method

    while(a>0 && b>0)
    {
        if(a>b) a=a%b;
        else b=b%a;
    }

    if(a==0) cout << "GCD is-e " << b;
    else cout << "GCD is-e" << a;

    
    return 0;
}
