#include <iostream>
using namespace std;
int main() {
    double p;
    cout << "Enter the required probability (e.g., 0.5 for 50%): ";
    cin >> p;

    if(p > 1 || p < 0){
        cout << "Probability entered is either less than 0 or greater than 1, this is not possible !";
        exit(EXIT_FAILURE);
    }

    double prob_unique = 1.0; // Probability of all unique birthdays
    int days_in_year = 365;
    int k = 0; // initially  Number of students

    // Calculate the number of students required
    while (prob_unique >= 1 - p) {
        k++;
        prob_unique *= static_cast<double>(days_in_year - k + 1) / days_in_year;
    }

    cout << "Number of students required: " << k << endl;

    return 0;
}

// g++ assign2_solution.cpp -o assign2_solution
// ./assign2_solution
