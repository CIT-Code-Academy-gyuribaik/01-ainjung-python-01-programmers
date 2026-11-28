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

