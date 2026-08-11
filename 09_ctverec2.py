from turtle import forward, left, exitonclick

# tohle kresli ctverec
for listek in range(20): # opakuje se 20x tak z toho vznkine kytka :-)
    for strana in range(4):
        forward(50)
        left(90)
    left(20)

exitonclick()

    