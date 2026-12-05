#암호 해독
def solution(cipher, code):
    answer = ""
    for x in range(code-1,len(cipher),code):
        answer=answer+cipher[x]
    return answer
  #최댓값 만들기 (2)
  def solution(number):
    number.sort()
    x=number[0]*number[1]
    y=number[-1]*number[-2]
    answer = x
    if x>y:
        answer=x
    elif y>x:
        answer=y

    return answer
    #중앙값 구하기
    def solution(array):
    array.sort(reverse=True)
    y=len(array)//2 
    answer = array[y]
    return answer
