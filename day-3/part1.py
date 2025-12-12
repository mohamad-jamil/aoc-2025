banks = []
with open("input.txt") as f:
    for line in f:
        banks.append(line.strip())

def get_largest_joltage(bank):
    # bank: 234234234234278
    # should return 78
    bank_nums = [int(x) for x in list(bank)]
    
    first_digit = max(bank_nums[:-1])
    first_index = bank_nums[:-1].index(first_digit)

    second_digit = max(bank_nums[first_index+1:])

    largest_joltage = int(str(first_digit) + str(second_digit))
    return largest_joltage


total = 0
for bank in banks:
    total += get_largest_joltage(bank)

print(total)