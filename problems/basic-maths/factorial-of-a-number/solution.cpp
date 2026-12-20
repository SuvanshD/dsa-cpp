// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;

long long int fact(int n)
{
    if(n==1 || n==0) return 1;
    else return n * fact(n-1);
}

int main() {
    int n;
    cin >> n;

    long long int ans = fact(n);
    cout << ans;
    return 0;
}
