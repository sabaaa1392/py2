def n():
    
    
    try:
        n=int(input('enter number 1:'))
        print('correct')
        n2=int(input('enter number 2:'))
        print ('correct')
        n3=int(input('enter number 3:'))
        print(n+n2+n3)
    except Exception as e:
        print('error',e)
n()
