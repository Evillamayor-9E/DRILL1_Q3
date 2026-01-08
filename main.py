
# if and if-else statement in python

from pyscript import display, document  # pyright: ignore[reportMissingImports]

def check_gwa(e): 
    document.getElementById('output1').innerHTML = ''
    
    GWA = int(document.getElementById('GWA').value)  

    if GWA > 74:
        remark = "Passed"

    else:
        remark = "Failed"

    document.getElementById('output1').innerHTML = remark
