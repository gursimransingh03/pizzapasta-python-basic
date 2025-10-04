
def pizza(nopizza):
    if nopizza==1:
         amt=12
        
    elif nopizza==2:
          amt=22
          
    elif nopizza>=3:
          amt=nopizza*10
    return amt
      
def pasta(nopasta):
    if nopasta==1:
        amt=8
    elif nopasta==2:
        amt=15
    elif nopasta>=3:
        amt=nopasta*7
    return amt
    
def gbread(nopizza):
    if nopizza>=3:
        gbrd= nopizza // 3
    else: 
        gbrd = 0
    return gbrd

def cdrink(nopasta):
    if nopasta>=3:
        cdrk= nopasta // 3 
    else: 
        cdrk = 0 
    return cdrk        
        
def bklava(gbread,cdrink):
    a=gbread
    b=cdrink
    if a<b:
        return a
    else :
        return b
      
    
  
        
        
          
        