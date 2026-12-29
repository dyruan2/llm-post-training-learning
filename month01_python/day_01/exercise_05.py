scores = [80, 90, 75, 88, 95, 60]
if len(scores)==0:
    print("数据为空")
else:
    total = sum(scores)
    average = total/len(scores)
    print(average)

    score_min=min(scores)
    score_max=max(scores)

    print(score_min)
    print(score_max)

# sum = 0
# for score in scores:
#     sum = sum +score
# l = len(scores)
# average = sum/l
# print(average)
# print(sum/l)
# print(sum/len(scores))

# max = scores[0]
# min = scores[0]
# i = 0
# while i < len(scores):
#     if max >= scores[i]:
#         if min >scores[i]:
#             min = scores[i]
#         i += 1
#     else :
#         if min >=max :
#             min = max
#         max = scores[i]
#         i += 1

# print(max)
# print(min)