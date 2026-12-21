ch= input().strip()
if ch=='A':
  print('None')
elif 'B' <=ch<='Z':
  prev_char = chr(ord(ch.lower()-1))
  print (prev_char)
else :
  print('None')