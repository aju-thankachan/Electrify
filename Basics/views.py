from django.shortcuts import render

# Create your views here.

def Sum(request):
    if request.method == 'POST':
        n1 = int(request.POST['txt_num1'])
        n2 = int(request.POST['txt_num2'])
        result = int(n1 + n2)
        return render(request,'Basics/Sum.html',{'result':result})
    else:
        return render(request,'Basics/Sum.html')

def Calculator(request):
    if request.method == 'POST':
        n1 = int(request.POST.get('txt_num1'))
        n2 = int(request.POST.get('txt_num2'))
        op = request.POST.get('btn_submit')

        if op == '+':
            result = int(n1 + n2)
        elif op == '-':
            result = int(n1 - n2)
        elif op == '*':
            result = int(n1 * n2)
        elif op == '/':
            result = int(n1 / n2)
        return render(request,'Basics/Calculator.html',{'result':result})
    else:
        return render(request,'Basics/Calculator.html')

def Largest(request):
    if request.method == 'POST':
        n1 = int(request.POST.get('txt_num1'))
        n2 = int(request.POST.get('txt_num2'))