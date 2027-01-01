#include <stdio.h>

int main() {
    int borrow[] = {5, 0, 3, 2, 5, 0, 1, 5, 4, 2};
    int n = 10;
    int i, sum = 0;
    int max, min;
    int zeroCount = 0;

    max = min = borrow[0];

    for (i = 0; i < n; i++) {
        sum += borrow[i];

        if (borrow[i] > max)
            max = borrow[i];

        if (borrow[i] < min)
            min = borrow[i];

        if (borrow[i] == 0)
            zeroCount++;
    }

    float average = (float)sum / n;

    int freq[100] = {0};
    for (i = 0; i < n; i++) {
        freq[borrow[i]]++;
    }

    int mode = borrow[0];
    int maxFreq = freq[mode];

    for (i = 0; i < 100; i++) {
        if (freq[i] > maxFreq) {
            maxFreq = freq[i];
            mode = i;
        }
    }

    printf("Average = %.2f\n", average);
    printf("Max = %d\n", max);
    printf("Min = %d\n", min);
    printf("Zero-borrow count = %d\n", zeroCount);
    printf("Mode = %d\n", mode);

    return 0;
}