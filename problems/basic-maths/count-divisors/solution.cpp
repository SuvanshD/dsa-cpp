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

    vector <int> div;

    for (int i = 1; i <= sqrt(n); i++)
    {
        if(n%i==0)
        {
            div.push_back(i);
            if(n/i!=i)
            {
                div.push_back(n/i);
            }
        }
    }

    cout << div.size();
    
    return 0;
}
