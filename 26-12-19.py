#홀수 vs 짝수
def solution(num_list):
    answer = 0
    w=0
    q=0
    for x in range(1,len(num_list),2):
        w=w+num_list[x]
    for y in range(0,len(num_list),2):
        q=q+num_list[y]
    if q>w:
        return q
    elif w>q:
        return w
    else:
        return w
#Integer part
  def solution(flo):
    answer = int(flo)
    return answer
    
