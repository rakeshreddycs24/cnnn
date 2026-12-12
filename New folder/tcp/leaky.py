def min(x, y):
    return x if x < y else y


drop = 0
count = 0

cap = int(input("Enter the bucket size:\n"))
process = int(input("Enter the processing rate:\n"))
nsec = int(input("Enter the number of seconds to simulate:\n"))

inp = []

for i in range(nsec):
    packet = int(input(f"Enter the size of packet entering at {i + 1} sec:\n"))
    inp.append(packet)

print("\nSecond | Received | Sent | Left | Dropped")
print("------------------------------------------")

for i in range(nsec):
    count += inp[i]

    if count > cap:
        drop = count - cap
        count = cap

    mini = min(count, process)
    count -= mini

    print(i + 1, "\t", inp[i], "\t", mini, "\t", count, "\t", drop)

    drop = 0

# Transmit remaining packets
i = nsec

while count != 0:
    if count > cap:
        drop = count - cap
        count = cap

    mini = min(count, process)
    count -= mini

    print(i + 1, "\t", 0, "\t", mini, "\t", count, "\t", drop)

    drop = 0
    i += 1