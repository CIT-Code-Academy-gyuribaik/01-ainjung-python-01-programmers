#transforming a sequence according to conditions 1
def solution(arr):
    answer=[]
    for x in arr:
        if x%2==0:
            y=0
            if x>=50:
                y=x//2
                answer.append(y)
        if x%2==1:
            if x<50:
                y=2*x
                answer.append(y)
        if x%2==0 and x<50:
            answer.append(x)
        if x%2==1 and x>50:
            answer.append(x)
    return answer
#Number of duplicate numbers
def solution(array, n):
    y=0
    for x in array:
        if x==n:
            y=y+1
    answer = y
    return answer
#인덱스 바꾸기
def solution(my_string, num1, num2):
    s=list(my_string)
    s[num1],s[num2]=s[num2],s[num1]
    return "".join(s)
