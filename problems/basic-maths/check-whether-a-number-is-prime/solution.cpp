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

    int count = 0;

    for (int i = 1; i <= sqrt(n); i++)
    {
        if(n%i==0)
        {
            count++;
        }
    }

    if(count==1) cout << "Prime";
    else cout << "Non-Prime";
    

    return 0;
}
