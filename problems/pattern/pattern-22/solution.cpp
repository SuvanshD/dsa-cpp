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

    for (int i = 0; i < 2 * n - 1; i++)
    {
        // star
        for (int j = 0; j < 2 * n - 1; j++)
        {
            int top = i;
            int left = j;
            int right = ((2 * n) - 2) - j;
            int bottom = ((2 * n) - 2) - i;

            int result = (n - min(min(top, left), min(bottom, right)));
            cout << result;
        }

        cout << endl;
    }

    return 0;
}
