def crcDivision(data, generator):
    data = list(data)
    genLen = len(generator)

    for i in range(len(data) - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                data[i + j] = '0' if data[i + j] == generator[j] else '1'

    return ''.join(data)


generator = input("Enter the generator polynomial:\n")
message = input("Enter the message:\n")

msgLen = len(message)
genLen = len(generator)

# Append zeros
temp = message + '0' * (genLen - 1)

print("Message appended with zeros:")
print(temp)

# Perform CRC division
temp = crcDivision(temp, generator)

# Display checksum
checksum = temp[msgLen:]

print("Checksum:")
print(checksum)

# Append checksum
message = message + checksum

print("Message with checksum appended:")
print(message)

# Receiver side
received = input("Enter the received message:\n")

temp = crcDivision(received, generator)

# Check remainder
remainder = temp[-(genLen - 1):]

if '1' not in remainder:
    print("Received polynomial is error-free")
else:
    print("Received polynomial contains error")