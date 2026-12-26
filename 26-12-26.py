#A sequence of numbers that divide evenly
def solution(arr, divisor):
    answer = []
    for x in arr:
        if x%divisor==0:
            answer.append(x)
    if len(answer)==0:
        return [-1]
    answer.sort()
    return answer
  #Number of divisors and addition
def solution(left, right):
    answer = 0
    for n in range(left, right + 1): 
        if int(n ** 0.5) ** 2 == n:
            answer -= n
        else:
            answer += n
    return answer
  #Flip array
  def solution(num_list):
    answer = []
    for x in range(len(num_list)-1,-1,-1):
        answer.append(num_list[x])
    return answer
    #Reversed string
    def solution(my_string):
    return my_string[::-1]
