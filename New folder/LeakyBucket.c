#include <stdio.h>

int min(int x, int y)
{
    if (x < y)
        return x;
    else
        return y;
}

int main()
{
    int drop = 0, mini, nsec, cap, count = 0;
    int i, inp[25], process;

    printf("Enter the bucket size:\n");
    scanf("%d", &cap);

    printf("Enter the processing rate:\n");
    scanf("%d", &process);

    printf("Enter the number of seconds to simulate:\n");
    scanf("%d", &nsec);

    for (i = 0; i < nsec; i++)
    {
        printf("Enter the size of packet entering at %d sec:\n", i + 1);
        scanf("%d", &inp[i]);
    }

    printf("\nSecond | Received | Sent | Left | Dropped\n");
    printf("------------------------------------------\n");

    for (i = 0; i < nsec; i++)
    {
        count += inp[i];

        if (count > cap)
        {
            drop = count - cap;
            count = cap;
        }

        mini = min(count, process);
        count = count - mini;

        printf("%d\t %d\t %d\t %d\t %d\n",
               i + 1, inp[i], mini, count, drop);

        drop = 0;
    }

    // Transmit remaining packets
    for (; count != 0; i++)
    {
        if (count > cap)
        {
            drop = count - cap;
            count = cap;
        }

        mini = min(count, process);
        count = count - mini;

        printf("%d\t %d\t %d\t %d\t %d\n",
               i + 1, 0, mini, count, drop);

        drop = 0;
    }

    return 0;
}
