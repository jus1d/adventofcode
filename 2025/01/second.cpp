#include <cassert>
#include <cstdlib>
#include <iostream>

using namespace std;

#define DIAL_SIZE 100

int main() {
    string line;
    int dial = 50;
    int password = 0;

    while (cin >> line) {
        int direction = line[0] == 'L' ? -1 : 1;
        long value = stol(line.substr(1));

        for (size_t i = 0; i < value; ++i) {
            dial += direction;
            dial %= DIAL_SIZE;
            if (dial < 0) {
                dial += DIAL_SIZE;
            }
            if (dial == 0) {
                password++;
            }
        }
    }

    cout << password << endl;

    return 0;
}
