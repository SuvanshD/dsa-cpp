// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;


int main() {
    
    int orig;
    cin >> orig;

    int n=orig;

    int last_digit;
    int sum = 0;

    while(n>0)
    {
        last_digit = n % 10;
        sum+= (last_digit*last_digit*last_digit);
        n/=10;
    }

    if(orig==sum) cout << "It is an Armstrong Number";
    else cout << "Not an Armstrong Number";

    return 0;
}
