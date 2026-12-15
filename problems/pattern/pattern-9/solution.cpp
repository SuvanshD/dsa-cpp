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

    for (int i = 0; i < 2 * n; i++)
    {
        if (i < n)
        {
            // space
            for (int j = 0; j < n - i -1; j++)
            {
                cout << " ";
            }

            // star
            for (int j = 0; j < (2 * i) + 1; j++)
            {
                cout << "*";
            }

            // space
            for (int j = 0; j < n - i - 1; j++)
            {
                cout << " ";
            }
            cout << endl;
        }
        else
        {
            // space
            for (int j = 0; j < i-n; j++)
            {
                cout << " ";
            }

            // star
            for (int j = 0; j < (2*((2*n)-i)) - 1; j++)
            {
                cout << "*";
            }

            // space
            for (int j = 0; j < i-n; j++)
            {
                cout << " ";
            }
            cout << endl;
        }
    }

    return 0;
}
