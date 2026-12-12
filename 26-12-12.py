#Add until it becomes greater than n
def solution(numbers, n):
    answer = 0
    for x in numbers:
        answer=answer+x
        if answer>n:
            return answer
#Finding an integer
def solution(num_list, n):
    answer = 0
    for x in num_list:
        if n==x:
            answer=1
    return answer
  #Performing different operations based on array length
  def solution(arr, n):
    answer = []
    if len(arr)%2==1:
        for i in range(0,len(arr),2):
            arr[i] += n
            
    if len(arr)%2==0:
        for i in range(1,len(arr),2):
             arr[i] += n

    return arr
