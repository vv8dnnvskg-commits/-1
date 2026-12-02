
#include <iostream>
#include <vector>
#include <string>
#include <cmath>
#include <algorithm>
#include <sstream>
#include <iomanip>

using std::cin;
using std::cout;
using std::string;
using std::vector;

class Equation {
private:
    double a, b, c;

public:
    Equation(double A, double B, double C) {
        a = A;
        b = B;
        c = C;
    }

    vector<double> getRoots() {
        vector<double> roots;

        if (a == 0) {
            if (b == 0) {
                return roots;
            }

            double d = -c / b;

            if (d < 0) {
                return roots;
            }

            if (d == 0) {
                roots.push_back(0);
            } else {
                roots.push_back(-std::sqrt(d));
                roots.push_back(std::sqrt(d));
            }

            return roots;
        }

        double D = b * b - 4 * a * c;

        cout << "Дискриминант D = " << D << '\n';

        if (D < 0) {
            return roots;
        }

        vector<double> tRoots;

        if (D == 0) {
            tRoots.push_back(-b / (2 * a));
        } else {
            double sqrtD = std::sqrt(D);
            tRoots.push_back((-b - sqrtD) / (2 * a));
            tRoots.push_back((-b + sqrtD) / (2 * a));
        }

        for (double t : tRoots) {
            if (t > 0) {
                roots.push_back(-std::sqrt(t));
                roots.push_back(std::sqrt(t));
            } else if (t == 0) {
                roots.push_back(0);
            }
        }

        std::sort(roots.begin(), roots.end());
        roots.erase(
            std::unique(roots.begin(), roots.end()),
            roots.end()
        );

        return roots;
    }

    void printRoots() {
        vector<double> roots = getRoots();

        if (a == 0 && b == 0 && c == 0) {
            cout << "Бесконечно много корней.\n";
        } else if (roots.empty()) {
            cout << "Действительных корней нет.\n";
        } else {
            cout << "Количество корней: " << roots.size() << '\n';

            for (int i = 0; i < static_cast<int>(roots.size()); i++) {
                cout << "x" << i + 1 << " = "
                     << std::setprecision(10) << roots[i] << '\n';
            }
        }
    }
};

bool readNumber(const string& text, double& number) {
    std::istringstream stream(text);
    char extra;

    if ((stream >> number) && !(stream >> extra)
        && std::isfinite(number)) {
        return true;
    }

    return false;
}

double inputCoefficient(const string& prompt, string value = "") {
    while (true) {
        string text;

        if (!value.empty()) {
            text = value;
            value.clear();
        } else {
            cout << prompt;
            cin >> text;
        }

        double number;

        if (readNumber(text, number)) {
            return number;
        }

        cout << "Ошибка! Введите действительное число.\n";
    }
}

int main(int argc, char* argv[]) {
    string values[3];
    int start = 1;

    if (argc > 1 && string(argv[1]) == "--quadratic") {
        start = 2;
    }

    double a = inputCoefficient(
        "Введите коэффициент A: ",
        argc > start ? argv[start] : ""
    );

    double b = inputCoefficient(
        "Введите коэффициент B: ",
        argc > start + 1 ? argv[start + 1] : ""
    );

    double c = inputCoefficient(
        "Введите коэффициент C: ",
        argc > start + 2 ? argv[start + 2] : ""
    );

    if (argc > 1 && string(argv[1]) == "--quadratic") {
        cout << "Квадратное уравнение:\n";

        if (a == 0) {
            cout << "Коэффициент A равен нулю: уравнение не квадратное.\n";
        } else {
            double D = b * b - 4 * a * c;

            if (D < 0) {
                cout << "Действительных корней нет.\n";
            } else if (D == 0) {
                cout << "x = " << -b / (2 * a) << '\n';
            } else {
                double sqrtD = std::sqrt(D);
                cout << "x1 = " << (-b - sqrtD) / (2 * a) << '\n';
                cout << "x2 = " << (-b + sqrtD) / (2 * a) << '\n';
            }
        }
    } else {
        cout << "Биквадратное уравнение:\n";

        Equation equation(a, b, c);
        equation.printRoots();
    }

    return 0;
}