#Lamb skewers
def solution(n, k):
    x=n//10
    answer = n*12000+k*2000-x*2000
    return answer
  #순서쌍의 개수
def solution(n):
    answer = 0
    for x in range(1,n+1):
        if n%x==0:
            answer=answer+1
    return answer
  #제출 내역
def solution(dot):
    answer = 0
    if dot[0]<0 and dot[1]<0:
        answer=3
    if dot[0]>0 and dot[1]<0:
        answer=4
    if dot[0]<0 and dot[1]>0:
        answer=2
    if dot[0]>0 and dot[1]>0:
        answer=1
    return answer
