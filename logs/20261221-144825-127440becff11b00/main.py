n =int(input())
tong =0
i=2
k = []
x=2
while n > i :
  if n % i ==0 :
    k .append(i)
  i +=1
for i in k :
  while i > x:
    if i % x !=0:
      x+=1
  else :
    k.remove(i)
 
print (sum(k))
    
    
  
  