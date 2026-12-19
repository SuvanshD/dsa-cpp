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

    if(n==0)
    {
        cout << 1;
    }

    else {
        int i=0;

        while(n>0)
        {
            i++;
            n/=10;
        }
        cout << i;
    }

    return 0;
}
