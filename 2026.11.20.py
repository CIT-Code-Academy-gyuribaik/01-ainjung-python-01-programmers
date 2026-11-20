#자연수 뒤집어 배열로 만들기
def solution(n):
    answer = []
    n=str(n)
    for x in n:
        x=int(x)
        answer.append(x)
    answer.reverse() 
    return answer
  #Comparing numbers
def solution(num1, num2):
    if num1==num2:
        return 1
    else:
        return -1
#Finding the remainder
def solution(num1, num2):
    answer = 0
    answer=num1%num2
    return answer
  #Age output
  def solution(age):
    x=2024-age-1
    answer = x
    return answer
    #Finding the difference between two numbers
    def solution(num1, num2):
    x=num1-num2
    answer = x
    return answer
    #Sharing Pizza (3)
    def solution(slice, n):
    w=n//slice
    if n%slice>0:
        w=w+1
    else:
        return w
    return w
    #Iced Americano
    def solution(money):
    x=money//5500
    y=money%5500
    answer = []
    answer.append(x)
    answer.append(y)
    return answer
