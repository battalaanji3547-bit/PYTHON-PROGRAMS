d={'aaple':5,'bannana':10,'ornge':8,'mango':15}
kd=['apple','bannana']
for k in kd:
    if k in d:
        del d[k]
    print(d)
