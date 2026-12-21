n =int(input())
k=-1
tong =0
for i in range (2,int((n**0.5)+1)):
  if n % i ==0:
    k = n
  else :
    continue 
for x in range (1,k) :
  if k % x ==0 :
    tong +=1
print (tong)
    
  
  