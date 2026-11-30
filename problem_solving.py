# def count_num(num):
#         return len(str(num))
# print(count_num(8899))
# print(count_num(899))
# print(count_num(99))

# def sum_even_digits(num):
#     total = 0
#     for i in str(num):
#         if int(i) % 2 ==0:
#             total += int(i)
#     return total
        
# print(sum_even_digits(89842))
# print(sum_even_digits(1357))

# def solve_consonant_shift(s):
#     forbidden = "AUOEIauoei"
#     filtered_chars = [i for i in s if i not in forbidden]
#     reversed_str = "".join(filtered_chars)
#     return reversed_str.lower()
# print(solve_consonant_shift("abdallah"))

# def get_middle(s: str) -> str:
#     mid = len(s) // 2
#     if len(s) % 2 !=0:
#         len(s) // 2 
#         return s[mid]
#     elif len(s) % 2 == 0:
#         return s[mid-1 : mid+1]

# print(get_middle("yala"))