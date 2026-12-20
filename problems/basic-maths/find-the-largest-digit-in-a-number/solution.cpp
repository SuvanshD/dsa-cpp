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

    int max_digit=0;
    int last_digit;

    while(n>0)
    {
        last_digit = n % 10;
        max_digit = max(max_digit,last_digit);
        n/=10;
    }
    cout << max_digit;
    return 0;
}
