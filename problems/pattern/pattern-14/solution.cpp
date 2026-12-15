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
        char letter = 'A';
        for(int j=0;j<i+1;j++)
        {
            cout << letter;
            letter ++;
        }
        cout << endl;
    }

    return 0;
}
