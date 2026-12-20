// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;


int main() {
    
    int n;
    cin >> n;

    int rev=0;
    int last_digit;

    if (n<0) n%=-1;

    while(n>0)
    {
        last_digit=n%10;

        rev = (rev*10)+last_digit;

        n/=10;
    }

    cout << rev;

    return 0;
}
