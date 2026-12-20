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

    int original = n;
    int reverse_num = 0;
    bool isPalindrome = false;

    if (n < 0 || n % 10 == 0)
    {
        isPalindrome = false;
    }
    else
    {
        int last_digit;
        while(n>0)
        {
            last_digit = n%10;
            reverse_num = (reverse_num*10)+last_digit;
            n/=10;
        }
        if(original==reverse_num) isPalindrome =true;
    }

    cout << isPalindrome;

    return 0;
}
