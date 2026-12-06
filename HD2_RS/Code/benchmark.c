#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

const int FIB_N[] = {5, 10, 15, 20, 25, 30, 35};
const int ARRAY_N[] = {100, 1000, 10000, 100000, 1000000, 10000000};
const int SAMPLE = 30;
const int BATCH_REPS = 10000;
const char *OUTPUT_CSV = "benchmark_c_results.csv";

double get_time_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int *read_input(const char *filename, int *scale) {
    FILE *f = fopen(filename, "r");
    if (f == NULL) {
        perror("Failed to open input file");
        exit(EXIT_FAILURE);
    }

    if (fscanf(f, "%d", scale) != 1) {
        fclose(f);
        exit(EXIT_FAILURE);
    }

    int *arr = (int *)malloc((size_t)(*scale) * sizeof(int));
    if (arr == NULL) {
        fclose(f);
        exit(EXIT_FAILURE);
    }

    for (int i = 0; i < *scale; i++) {
        if (fscanf(f, "%d", &arr[i]) != 1) {
            free(arr);
            fclose(f);
            exit(EXIT_FAILURE);
        }
    }

    fclose(f);
    return arr;
}

int linear_search(const int *arr, int scale, int x) {
    for (int i = 0; i < scale; i++) {
        if (arr[i] == x) {
            return i;
        }
    }
    return -1;
}

void merge(int *arr, int *temp, int l, int m, int r) {
    int i = l;
    int j = m + 1;
    int k = l;

    while (i <= m && j <= r) {
        if (arr[i] <= arr[j]) {
            temp[k] = arr[i];
            i++;
        } else {
            temp[k] = arr[j];
            j++;
        }
        k++;
    }

    while (i <= m) {
        temp[k] = arr[i];
        i++;
        k++;
    }

    while (j <= r) {
        temp[k] = arr[j];
        j++;
        k++;
    }

    for (int idx = l; idx <= r; idx++) {
        arr[idx] = temp[idx];
    }
}

void merge_sort(int *arr, int *temp, int l, int r) {
    if (l >= r) {
        return;
    }

    int m = l + (r - l) / 2;
    merge_sort(arr, temp, l, m);
    merge_sort(arr, temp, m + 1, r);
    merge(arr, temp, l, m, r);
}

void sort_array(int *arr, int scale) {
    if (scale <= 1) {
        return;
    }
    int *temp = (int *)malloc((size_t)scale * sizeof(int));
    if (temp == NULL) {
        exit(EXIT_FAILURE);
    }
    merge_sort(arr, temp, 0, scale - 1);
    free(temp);
}

void print_first_10(const int *arr, int scale) {
    int limit = (scale < 10) ? scale : 10;
    for (int i = 0; i < limit; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}



__attribute__((noinline)) long long fibonacci(int lim) {
    if (lim <= 1) {
        return lim;
    }
    return fibonacci(lim - 1) + fibonacci(lim - 2);
}

int main(void) {
    FILE *csvfile = fopen(OUTPUT_CSV, "w");
    if (csvfile == NULL) {
        perror("Failed to open CSV file");
        return EXIT_FAILURE;
    }

    fprintf(csvfile, "Language,Algorithm,Input_Size,Sample_Round,Time_Seconds,Result\n");

    int num_array_n = sizeof(ARRAY_N) / sizeof(ARRAY_N[0]);
    int num_fib_n = sizeof(FIB_N) / sizeof(FIB_N[0]);
    char filename[64];

    for (int idx = 0; idx < num_array_n; idx++) {
        int n = ARRAY_N[idx];
        snprintf(filename, sizeof(filename), "input_%d.txt", n);

        int scale = 0;
        int *arr = read_input(filename, &scale);

        int reps_lise = (scale <= 10000) ? BATCH_REPS : 1;
        for (int i = 0; i < SAMPLE; i++) {
            volatile int result_lise = -1;
            double start_lise = get_time_sec();
            for (int rep = 0; rep < reps_lise; rep++) {
                result_lise = linear_search(arr, scale, -1);
            }
            double end_lise = get_time_sec();
            double elapsed = (end_lise - start_lise) / (double)reps_lise;

            printf("Linear Search N=%d | Round %d: %.12fs\n", scale, i + 1, elapsed);
            fprintf(csvfile, "C,Linear Search,%d,%d,%.12f,%d\n", scale, i + 1, elapsed, result_lise);
        }

        int *arr_copy = (int *)malloc((size_t)scale * sizeof(int));
        if (arr_copy == NULL) {
            free(arr);
            fclose(csvfile);
            return EXIT_FAILURE;
        }

        for (int i = 0; i < SAMPLE; i++) {
            memcpy(arr_copy, arr, (size_t)scale * sizeof(int));

            double start_meso = get_time_sec();
            sort_array(arr_copy, scale);
            double end_meso = get_time_sec();
            double elapsed = end_meso - start_meso;

            printf("Merge Sort    N=%d | Round %d: %.12fs\n", scale, i + 1, elapsed);
            fprintf(csvfile, "C,Merge Sort,%d,%d,%.12f,Sorted\n", scale, i + 1, elapsed);
        }

        free(arr_copy);
        free(arr);
    }

    for (int idx = 0; idx < num_fib_n; idx++) {
        int n = FIB_N[idx];
        volatile int input_n = n;
        int reps_fib = (n <= 15) ? BATCH_REPS : 1;

        for (int i = 0; i < SAMPLE; i++) {
            volatile long long res_fib = 0;
            double start_fib = get_time_sec();
            for (int rep = 0; rep < reps_fib; rep++) {
                res_fib = fibonacci(input_n);
            }
            double end_fib = get_time_sec();
            double elapsed = (end_fib - start_fib) / (double)reps_fib;

            printf("Fibonacci     N=%d | Round %d: %.12fs\n", n, i + 1, elapsed);
            fprintf(csvfile, "C,Fibonacci Recursion,%d,%d,%.12f,%lld\n", n, i + 1, elapsed, res_fib);
        }
    }

    fclose(csvfile);
    return 0;
}