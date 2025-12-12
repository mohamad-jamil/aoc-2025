banks = []
with open("input.txt") as f:
    for line in f:
        banks.append(line.strip())


def get_digit(bank_nums, remaining_digits):
    # nums: an array of numbers (initially bank_nums)
    # remaining_digits: how many digits I have left to collect (initially 12)
    # print(f"bank_nums: {bank_nums}, digits: {remaining_digits}")

    if remaining_digits == 0:
        return ("", [])

    if len(bank_nums) == remaining_digits:
        return (str(bank_nums[0]), bank_nums[1:])
    
    digit = max(bank_nums[:-(remaining_digits - 1)] if remaining_digits > 1 else bank_nums)
    index = bank_nums.index(digit)
    return (str(digit), bank_nums[index+1:])


def get_largest_joltage(bank):
    # bank: 234234234234278
    # should return 4 34234234278
    bank_nums = [int(x) for x in list(bank)]

    largest_joltage = ""
    remaining_digits = 12
    digit, bank_nums = get_digit(bank_nums, remaining_digits)
    while bank_nums != []:
        largest_joltage += digit
        remaining_digits -= 1
        if remaining_digits > 0:
            digit, bank_nums = get_digit(bank_nums, remaining_digits)
        else:
            break

    # print(f"BANK: {bank}, ANSWER: {int(largest_joltage + digit)}")
    if len(largest_joltage) != 12:
        largest_joltage += digit
        # print(f"BANK: {bank}, ANSWER: {int(largest_joltage + digit)}")

    if len(largest_joltage) != 12:
        print(f"BANK: {bank}, ANSWER: {int(largest_joltage)}")
        print("ALERT")

    return int(largest_joltage)
    

total = 0
# print(get_largest_joltage("234234234234278"))
for bank in banks:
    total += get_largest_joltage(bank)

print(total)