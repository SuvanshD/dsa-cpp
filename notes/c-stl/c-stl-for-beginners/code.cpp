// Problem :
// Link    :
// Pattern :
// Time    :
// Space   :

#include <bits/stdc++.h>

using namespace std;

void pair_example()
{
    pair<int, int> p = {1, 2};
    cout << p.first << " " << p.second << endl;

    pair<int, pair<int, int>> p1 = {3, {4, 5}};
    cout << p1.first << " " << p1.second.first << " " << p1.second.second << endl;

    pair<int, int> arr[] = {{6, 7}, {8, 9}};
    cout << arr[0].first << " " << arr[0].second << " " << arr[1].first << " " << arr[1].second << endl;
}

void vector_example()
{
    vector<int> v;

    v.push_back(1);

    for (int x : v)
    {
        cout << x << endl;
    }
    cout << endl;

    v.emplace_back(2);

    for (int x : v)
    {
        cout << x << endl;
    }
    cout << endl;

    // Pair

    vector<pair<int, int>> v1;

    v1.push_back({1, 2});
    v1.emplace_back(3, 2);
    cout << v1[1].first << endl
         << endl;

    vector<int> v2(5, 20);

    for (int x : v2)
    {
        cout << x << endl;
    }
    cout << endl;

    vector<int> v3(v2);
    for (int x : v3)
    {
        cout << x << endl;
    }
    cout << endl;

    // Iterators

    vector<int>::iterator it = v2.begin();

    for (int i = 0; i < v2.size(); i++)
    {
        cout << *(it) << endl;
        it++;
    }

    cout << endl;

    cout << *(it) << endl
         << endl;

    for (vector<int>::iterator it = v2.begin(); it != v2.end(); it++)
    {
        cout << *(it) << endl;
    }

    cout << endl;

    for (auto it = v2.begin(); it != v2.end(); it++)
    {
        cout << *(it) << endl;
    }

    cout << endl;

    for (auto it : v2)
    {
        cout << it << endl;
    }

    cout << endl;

    // erase

    vector<int> v4 = {1, 2, 3, 4, 5, 6};

    for (auto it : v4)
    {
        cout << it << endl;
    }
    cout << endl;

    v4.erase(v4.begin() + 2);
    for (auto it : v4)
    {
        cout << it << endl;
    }

    cout << endl;

    v4.erase(v4.begin() + 1, v4.begin() + 3);
    for (auto it : v4)
    {
        cout << it << endl;
    }
    cout << endl;

    v4.insert(v4.begin() + 1, 2);

    for (auto it : v4)
    {
        cout << it << endl;
    }
    cout << endl;

    v4.insert(v4.begin() + 1, 2, 3);
    for (auto it : v4)
    {
        cout << it << endl;
    }
    cout << endl;
    
    vector<int> copy_vec(2, 50);
    
    v4.insert(v4.begin() + 1, copy_vec.begin(), copy_vec.end());
    for (auto it : v4)
    {
        cout << it << endl;
    }
    cout << endl;
}

int main()
{

    vector_example();

    return 0;
}
