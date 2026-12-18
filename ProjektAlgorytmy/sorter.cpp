#include <iostream>
#include <vector>
#include <fstream>
#include <chrono>
#include <cstdlib>

using namespace std;

void insertionSort(vector<int>& arr) {
    for (int i = 1; i < arr.size(); ++i) {
        int klucz = arr[i];
         int j = i - 1;
        while(j >= 0 && arr[j] > klucz) {
            arr[j + 1] = arr[j];
            j--;
        }
      arr[j + 1] = klucz;
    }
}

void shellSort(vector<int>& arr) {
    int przyrosty[] = {1, 5, 19, 41, 109, 209, 505, 929, 2161, 3905, 8929, 16001, 36289};
    int n = arr.size();
    
    int p = 0;
    while (p < 13 && przyrosty[p] < n) p++;
    p--;

    for (; p >= 0; p--) {
        int gap = przyrosty[p];
        for (int i = gap; i < n; i++) {
            int temp = arr[i];
            int j;
            for (j = i; j >= gap && arr[j - gap] > temp; j -= gap) {
                arr[j] = arr[j - gap];
            }
            arr[j] = temp;
        }
    }
}

void selectionSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; i++) {
        int min_idx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[min_idx]) min_idx = j;
        }
        swap(arr[min_idx], arr[i]);
    }
}

void heapify(vector<int>& arr, int n, int i) {
    int najwiekszy = i;
    int lewy = 2 * i + 1;
    int prawy = 2 * i + 2;

    if (lewy < n && arr[lewy] > arr[najwiekszy]) 
        najwiekszy = lewy;
    if (prawy < n && arr[prawy] > arr[najwiekszy]) 
        najwiekszy = prawy;

    if (najwiekszy != i) {
        swap(arr[i], arr[najwiekszy]);
        heapify(arr, n, najwiekszy);
    }
}
    
void heapSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = n / 2 - 1; i >= 0; i--) heapify(arr, n, i);
    for (int i = n - 1; i > 0; i--) {
        swap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}

int partitionLeft(vector<int>& arr, int low, int high) {
    int pivot = arr[low];
    int i = low;
    for (int j = low + 1; j <= high; j++) {
        if (arr[j] < pivot) {
            i++;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i], arr[low]);
    return i;
}

void quickSortLeft(vector<int>& arr, int low, int high) {
    if (low < high) {
        int pi = partitionLeft(arr, low, high);
        quickSortLeft(arr, low, pi - 1);
        quickSortLeft(arr, pi + 1, high);
    }
}

void quickSortRandom(vector<int>& arr, int low, int high) {
    if (low < high) {
        int losowy = low + rand() % (high - low + 1);
        swap(arr[losowy], arr[low]); 
        int pi = partitionLeft(arr, low, high);
        quickSortRandom(arr, low, pi - 1);
        quickSortRandom(arr, pi + 1, high);
    }
}


int main(int argc, char* argv[]) {
    if (argc != 2) return 1; 
    
    int wybor = atoi(argv[1]);

    vector<int> tablica;
    ifstream plik("dane.txt");
    int liczba;
    while (plik >> liczba) {
        tablica.push_back(liczba);
    }
    plik.close();

    auto start = chrono::high_resolution_clock::now();

    if (wybor == 1) insertionSort(tablica);
    else if (wybor == 2) shellSort(tablica);
    else if (wybor == 3) selectionSort(tablica);
    else if (wybor == 4) heapSort(tablica);
    else if (wybor == 5) quickSortLeft(tablica, 0, tablica.size() - 1);
    else if (wybor == 6) quickSortRandom(tablica, 0, tablica.size() - 1);

    auto stop = chrono::high_resolution_clock::now();
    chrono::duration<double, std::milli> czas = stop - start;

    ofstream wyjscie("posortowane.txt");
    for (int i = 0; i < tablica.size(); i++) {
        wyjscie << tablica[i] << "\n";
    }
    wyjscie.close();

    cout << czas.count() << endl;

    return 0;
}