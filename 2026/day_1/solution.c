#include <stdio.h>
#include <stdlib.h>

int intcmp(const void* a, const void* b) { return *(int*)a - *(int*)b; }

int main()
{
    FILE* f = fopen("data.txt", "r");
    int num[5000], n = 0;
    while (fscanf(f, "%d", &num[n]) == 1)
        n++;
    fclose(f);

    qsort(num, n, sizeof(int), intcmp);

    int uniq[n], counts[n], uniq_i = 0;
    uniq[0] = num[0];
    counts[0] = 1;

    for (int i = 1; i < n; i++) {
        if (num[i] == uniq[uniq_i]) {
            counts[uniq_i]++;
        } else {
            uniq_i++;
            uniq[uniq_i] = num[i];
            counts[uniq_i] = 1;
        }
    }

    int a, a_co, b, b_co, c, c_co;
    a = a_co = b = b_co = c = c_co = 0;

    for (int i = 0; i < uniq_i; i++) {
        if (counts[i] > c_co) {
            c_co = counts[i];
            c = uniq[i];
        }

        if (c_co > b_co) {
            int tmp_co = c_co, tmp = c;
            c_co = b_co;
            c = b;
            b_co = tmp_co;
            b = tmp;
        }

        if (b_co > a_co) {
            int tmp_co = b_co, tmp = b;
            b_co = a_co;
            b = a;
            a_co = tmp_co;
            a = tmp;
        }
    }

    printf("Answer: %d\n", a * b * c);

    return 0;
}
