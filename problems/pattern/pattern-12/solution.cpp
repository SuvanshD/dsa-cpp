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

    for(int i=0;i<n;i++)
    {
        //num
        for(int j=0;j<i+1;j++)
        {
            cout<<j+1;
        }
        //space
        for(int j=0;j<2*(n-i-1);j++)
        {
            cout << " ";
        }

        //num
        for(int j=i+1;j>0;j--)
        {
            cout<<j;
        }

        
        cout << endl;
    }

    return 0;
}
