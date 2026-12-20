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

    int count=0;
    int last_digit;

    while (n>0)
    {
        last_digit = n % 10;

        if(last_digit%2==1)
        {
            count++;
        }

        n/=10;
    }

    cout << count;
    
    return 0;
}
