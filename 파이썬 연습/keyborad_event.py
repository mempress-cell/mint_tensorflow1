import turtle

turtle.setup(850,500)

my_ttl=turtle.getturtle()
i,k,tX,tY=0,0,0,0
my_ttl.shape('turtle')
my_ttl.penup()
tX,tY=-500,250
my_ttl.goto(tX,tY)

for i in range(1,10):
    for k in range(2,10):
        my_ttl.goto(tX+80*k,tY-40*i)
        gugu=str(k)+'X'+str(i)+'='+str(k*i)
        my_ttl.write(gugu,font=('Arial',12,'bold'))
