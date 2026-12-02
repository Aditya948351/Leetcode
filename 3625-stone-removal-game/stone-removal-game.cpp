class Solution {
public:
    bool canAliceWin(int n) {
        int take = 10;
        bool alice_turn = true;

        while(n>=take)  {
            n = n - take;
            take = take - 1;
            alice_turn = !alice_turn;
        }
        return !alice_turn;      
    }
};