#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using namespace std;

vector<string> string_split(const string& s, char delimiter) {
    vector<string> tokens;
    size_t start = 0;
    size_t end;

    while ((end = s.find(delimiter, start)) != string::npos) {
        string token = s.substr(start, end - start);
        tokens.push_back(token);
        start = end + 1;
    }

    string token = s.substr(start);
    tokens.push_back(token);

    return tokens;
}

struct Point {
    int x;
    int y;

    string display() {
        return "(" + to_string(this->x) + ", " + to_string(this->y) + ")";
    }
};

int square(Point p, Point q) {
    int dx = abs(p.x - q.x) + 1;
    int dy = abs(p.y - q.y) + 1;
    return dx * dy;
}

int main() {
    string line;
    vector<Point> points;

    while (cin >> line) {
        vector<string> parts = string_split(line, ',');
        Point p;
        p.x = stoi(parts[0]);
        p.y = stoi(parts[1]);

        points.push_back(p);
    }

    Point p, q;
    int max_square = 0;
    for (size_t i = 0; i < points.size(); ++i) {
        for (size_t j = i + 1; j < points.size(); ++j) {
            p = points[i];
            q = points[j];

            max_square = max(max_square, square(p, q));
        }
    }

    cout << max_square << endl;

    return 0;
}
