// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;

int main()
{

    int n;
    cin >> n;

    for (int i = 0; i < n; i++)
    {
        // space
        char ch = 'A';

        for (char j = ch + (n - i - 1); j < ch + n; j++)
        {
            cout << j;
        }
        cout << endl;
    }

    return 0;
}
