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

    int sum=0;

    for (int i = 1; i < sqrt(n); i++)
    {
        if(n%i==0)
        {
            sum+=i;
            if(n/i!=i)
            {
                sum+=n/i;
            }
        }
    }

    sum-=n;

    if(sum==n)cout << "It is a Perfect number";
    else cout << "It is not a Perfect Number " << sum;
    
    return 0;
}
