#include <stdio.h>

int add(int a, int b) {
    int result;
    result = a + b;
    return result;
}

int main() {
    int total;
    total = add(2, 3);
    printf("total = %d\n", total);

    int unused_var = 99;

    for (int i = 0; i < 10; i++) {
        if (i == 5)
            goto done;
    }
done:
    printf("done\n");
    return 0;
}
